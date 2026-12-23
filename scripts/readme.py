# /// script
# requires-python = ">=3.12"
# dependencies = ["jinja2"]
# ///
"""Script for generating README.md from tools.json."""

import json
from pathlib import Path

from jinja2 import Environment, FileSystemLoader  # type: ignore[ty:unresolved-import]


def load_tools(tools_path: Path) -> list:
    with open(tools_path) as f:
        return json.load(f)["categories"]


def short(count: int) -> str:
    """1234 -> 1.2k, rounded down."""
    for size, suffix in ((10**9, "B"), (10**6, "M"), (10**3, "k")):
        if count >= size:
            whole, tenth = divmod(count * 10 // size, 10)
            return f"{whole}.{tenth}{suffix}" if tenth else f"{whole}{suffix}"
    return str(count)


def cell(lines: list[str]) -> str:
    return "<br>".join(lines) or "—"


def popularity(tool: dict) -> str:
    metrics = tool.get("metrics", {})
    shared = "\\*" if metrics.get("shared_repo") else ""
    lines = []
    if "stars" in metrics:
        lines.append(f"★ {short(metrics['stars'])}{shared}")
    if "downloads" in metrics:
        lines.append(f"↓ {short(metrics['downloads'])}")
    return cell(lines)


def activity(tool: dict) -> str:
    metrics = tool.get("metrics", {})
    shared = "\\*" if metrics.get("shared_repo") else ""
    lines = []
    for field, noun in (("contributors", "contributor"), ("open_prs", "open PR")):
        if field in metrics:
            count = metrics[field]
            lines.append(f"{short(count)} {noun}{'' if count == 1 else 's'}{shared}")
    return cell(lines)


def labels(tool: dict) -> str:
    metrics = tool.get("metrics", {})
    license = [metrics["license"]] if "license" in metrics else []
    return cell(license + [f"**{label}**" for label in metrics.get("labels", [])])


def environment(template_dir: Path) -> Environment:
    env = Environment(loader=FileSystemLoader(template_dir))
    env.filters["escape_pipe"] = lambda s: s.replace("|", "\\|")
    env.filters |= {"popularity": popularity, "activity": activity, "labels": labels}
    return env


def generate_readme():
    try:
        repo_root = Path(__file__).parent.parent
        tools_path = repo_root / "tools.json"
        template_dir = repo_root / "template"

        categories = load_tools(tools_path)
        for cat in categories:
            cat["tools"] = dict(
                sorted(cat["tools"].items(), key=lambda x: x[0].lower())
            )
        total_tools = sum(len(cat["tools"]) for cat in categories)

        template = environment(template_dir).get_template("README.md.j2")

        readme_content = template.render(
            categories=categories,
            total_tools=total_tools,
        )

        readme_path = repo_root / "README.md"
        with open(readme_path, "w") as f:
            f.write(readme_content)

        print(f"Successfully generated README at {readme_path}")

    except FileNotFoundError as e:
        print(f"Error: Could not find required file: {e.filename}")
    except Exception as e:
        print(f"Error: {str(e)}")


if __name__ == "__main__":
    generate_readme()
