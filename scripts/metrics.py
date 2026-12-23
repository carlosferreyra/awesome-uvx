# /// script
# requires-python = ">=3.12"
# dependencies = ["httpx"]
# ///
"""Collect the shared awesome-list indicators and store them in tools.json.

Values that can't be fetched keep their previous value. The run fails only when a
whole source returns nothing. Needs GH_TOKEN.
"""

import json
import logging
import os
import re
import time
from concurrent.futures import ThreadPoolExecutor
from datetime import date, timedelta
from pathlib import Path

import httpx  # type: ignore[ty:unresolved-import]

logging.basicConfig(level=logging.INFO, format="%(levelname)s %(message)s")
logging.getLogger("httpx").setLevel(logging.WARNING)
log = logging.getLogger(__name__)

TOOLS_JSON = Path(__file__).parent.parent / "tools.json"
NEW_FOR = timedelta(days=90)
QUIET_AFTER = timedelta(days=365)
FIELDS = ("first_release", "downloads", "license", "stars", "contributors", "open_prs")
GITHUB_REPO = re.compile(r"^https?://(?:www\.)?github\.com/([\w.-]+)/([\w.-]+)")
SOURCE_LABELS = ("source", "source code", "repository", "code", "github", "homepage")
REPO_QUERY = """
fragment f on Repository {
  nameWithOwner stargazerCount isArchived
  licenseInfo { spdxId }
  pullRequests(states: OPEN) { totalCount }
}
"""


def github_repo(url: str | None) -> str | None:
    match = GITHUB_REPO.match(url or "")
    if not match or match[1] in ("sponsors", "orgs", "users"):
        return None
    return f"{match[1]}/{match[2].removesuffix('.git')}"


def find_repo(url: str, project_urls: dict[str, str]) -> str | None:
    links = {label.lower(): link for label, link in project_urls.items()}
    preferred = [links.get(label) for label in SOURCE_LABELS]
    return next(filter(None, map(github_repo, [url, *preferred, *links.values()])), None)


def get(client: httpx.Client, url: str) -> httpx.Response | None:
    for attempt in range(4):
        try:
            response = client.get(url)
            if response.status_code == 429:
                time.sleep(15 * (attempt + 1))
                continue
            response.raise_for_status()
            return response
        except httpx.HTTPError as error:
            log.warning("%s: %s", url, error)
            return None
    log.warning("%s: still rate limited", url)
    return None


def pypi(client: httpx.Client, package: str, tool: dict) -> tuple[dict, str | None]:
    url = f"https://github.com/{tool['repo']}" if "repo" in tool else tool["url"]
    response = get(client, f"https://pypi.org/pypi/{package}/json")
    if response is None:
        return {}, github_repo(url)
    data = response.json()
    uploads = [f["upload_time"][:10] for files in data["releases"].values() for f in files]
    found = {"first_release": min(uploads)} if uploads else {}
    if data["info"].get("license_expression"):
        found["license"] = data["info"]["license_expression"]
    return found, find_repo(url, data["info"].get("project_urls") or {})


def pypi_downloads(client: httpx.Client, packages: dict[str, str]) -> dict[str, dict]:
    found, failures = {}, 0
    for name, package in packages.items():
        # Stop during an outage instead of using up the job's time limit.
        if failures == 3:
            log.warning("pypistats.org: giving up after 3 failures in a row")
            break
        response = get(client, f"https://pypistats.org/api/packages/{package.lower()}/recent")
        failures = 0 if response else failures + 1
        if response:
            found[name] = {"downloads": response.json()["data"]["last_month"]}
    return found


def github(client: httpx.Client, repos: list[str]) -> dict[str, dict]:
    found = {}
    for start in range(0, len(repos), 50):
        batch = repos[start : start + 50]
        parts = []
        for i, repo in enumerate(batch):
            owner, name = repo.split("/")
            parts.append(f'r{i}: repository(owner: "{owner}", name: "{name}") {{ ...f }}')
        response = client.post(
            "https://api.github.com/graphql", json={"query": f"{{ {' '.join(parts)} }} {REPO_QUERY}"}
        )
        response.raise_for_status()
        for i, repo in enumerate(batch):
            node = (response.json().get("data") or {}).get(f"r{i}")
            if node is None:
                log.warning("%s: not found on GitHub", repo)
                continue
            found[repo] = {
                "stars": node["stargazerCount"],
                "open_prs": node["pullRequests"]["totalCount"],
                "archived": node["isArchived"],
                "repo": node["nameWithOwner"],
            }
            spdx = (node["licenseInfo"] or {}).get("spdxId")
            if spdx and spdx != "NOASSERTION":
                found[repo]["license"] = spdx
    return found


def contributors(client: httpx.Client, repo: str) -> dict:
    response = get(client, f"https://api.github.com/repos/{repo}/contributors?per_page=1&anon=1")
    if response is None or response.status_code == 204:
        return {}
    last = response.links.get("last")
    return {"contributors": int(httpx.URL(last["url"]).params["page"]) if last else len(response.json())}


def labels(metrics: dict, last_release: str | None, archived: bool, today: date) -> list[str]:
    result = []
    first = metrics.get("first_release")
    if first and today - date.fromisoformat(first) < NEW_FOR:
        result.append("New")
    if last_release and today - date.fromisoformat(last_release) > QUIET_AFTER:
        result.append("Quiet")
    if archived:
        result.append("Archived")
    return result


def main() -> int:
    data = json.loads(TOOLS_JSON.read_text())
    tools = {n: t for c in data["categories"] for n, t in c["tools"].items() if t.get("pypi") is not False}
    names = {name: name.split("[")[0] for name in tools}
    web = httpx.Client(timeout=20, follow_redirects=True, headers={"User-Agent": "awesome-uvx"})
    api = httpx.Client(
        timeout=30, follow_redirects=True, headers={"Authorization": f"Bearer {os.environ['GH_TOKEN']}"}
    )

    with ThreadPoolExecutor(8) as pool:
        registry = dict(zip(tools, pool.map(lambda n: pypi(web, names[n], tools[n]), tools)))
        repos = sorted({repo for _, repo in registry.values() if repo})
        hosted = github(api, repos)
        people = dict(zip(hosted, pool.map(lambda r: contributors(api, r), hosted)))
    downloads = pypi_downloads(web, names)

    used = [hosted[repo]["repo"] for _, repo in registry.values() if repo in hosted]
    for name, tool in tools.items():
        found, repo = registry[name]
        old = tool.get("metrics", {})
        source = hosted.get(repo, {}) | people.get(repo, {})
        fresh = old | source | found | downloads.get(name, {})
        metrics = {field: fresh[field] for field in FIELDS if field in fresh}
        if (used.count(source["repo"]) > 1) if source else old.get("shared_repo"):
            metrics["shared_repo"] = True
        archived = source.get("archived", "Archived" in old.get("labels", []))
        metrics["labels"] = labels(metrics, tool.get("last_release"), archived, date.today())
        tool["metrics"] = metrics

    TOOLS_JSON.write_text(json.dumps(data, indent=2) + "\n")
    sources = {
        "PyPI": sum(bool(found) for found, _ in registry.values()),
        "pypistats.org": len(downloads),
        "GitHub": len(hosted),
        "GitHub contributors": sum(map(bool, people.values())),
    }
    for source, count in sources.items():
        log.info("%s: %d results", source, count)
    return 0 if all(sources.values()) else 1


if __name__ == "__main__":
    raise SystemExit(main())
