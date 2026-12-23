# Contributing to Awesome UVX

Thank you for your interest in contributing to Awesome UVX! This document provides guidelines for
contributing to this curated list of Python CLI tools.

## Adding a New Tool

This list covers Python command-line tools that install with `uvx` or `pipx`.

<!-- Shared by awesome-bunx, awesome-uvx and awesome-cargo-install.
     Edit it in carlosferreyra/.github (awesome-lists/policy.md), then copy it here. -->

### What gets listed

Any tool is welcome, whatever its age, stars or downloads. It must:

1. Install from this list's registry and run as a command-line tool.
2. Pass this repository's install check.
3. Have public source code, and an accurate description and link.
4. Do something useful that its description makes clear.
5. Not be malicious, deceptive or a copy of another package.

You may submit your own tool. Say so in the pull request.

Mention anything a user needs first, such as an account, payment, credentials, another program or a
specific platform.

Stars, downloads, contributors and similar numbers help readers judge a tool. They never decide
whether it's added, kept or removed.

### Updating, replacing or removing a tool

Prefer the smallest fix that makes an entry useful again, such as a corrected command, link,
description or version note.

A tool is removed only if it:

- can no longer be installed;
- stays broken on a platform it supports;
- turns out to be deceptive or malicious; or
- has a serious security problem that an upgrade or a usage note can't solve.

Being archived, finished, quiet, unpopular or less popular than an alternative isn't a reason to
remove it. A temporary outage or an unsupported environment isn't either.

To replace a tool, explain what users gain and lose by switching.

<!-- End of shared policy -->

### Required Information

Each tool entry needs:

- A unique package name (as it appears on PyPI)
- A brief, clear description
- A link to its documentation or repository
- A list of executable commands the package installs

### Where to Edit

All tool data lives in a single file at the root of the repository: **`tools.json`**.

The file has a top-level `"categories"` array. Find the category that best fits your tool and add
an entry to its `"tools"` object. If no existing category fits, you can propose a new one (see
below).

### JSON Format

```json
{
  "categories": [
    {
      "name": "Category Name",
      "slug": "category-slug",
      "tools": {
        "your-package-name": {
          "description": "Brief description of the tool",
          "url": "https://link-to-documentation-or-repo",
          "execs": ["executable1", "executable2"]
        }
      }
    }
  ]
}
```

**Field reference:**

| Field        | Required | Description                                                   |
| :----------- | :------: | :------------------------------------------------------------ |
| `description`| yes      | One-line description of what the tool does                    |
| `url`        | yes      | Link to official docs or repo (`http://` or `https://` only)  |
| `execs`      | yes      | Non-empty list of binary names installed by the package       |
| `examples`   | no       | List of example objects (see below)                           |
| `repo`       | no       | GitHub `owner/name`, only if PyPI links to the wrong repo or none |

`version`, `last_release` and `metrics` are filled in by the weekly sync. Please don't add or edit
them in pull requests.

> **Tip:** The package name key is what gets passed to `uvx --from <package>`. If the binary name
> differs from the package name (e.g. package `qrcode` installs binary `qr`), make sure `execs`
> reflects the actual binary name.

### Adding Examples

The `examples` field is optional but encouraged when the invocation is non-obvious — for example
when the package name differs from the binary, piped input is required, or a subcommand is needed
to do anything useful.

Keep examples inside their tool definition in `tools.json`. The README template displays them in
collapsible blocks below the category table.

Each example is an object with a required `cmd` and an optional `description`:

```json
"your-package-name": {
  "description": "...",
  "url": "...",
  "execs": ["binary-name"],
  "examples": [
    {
      "cmd": "uvx --from your-package-name binary-name --some-flag",
      "description": "What this example does"
    }
  ]
}
```

**Example field reference:**

| Field         | Required | Description                                        |
| :------------ | :------: | :------------------------------------------------- |
| `cmd`         | yes      | Full shell command the user can copy and run       |
| `description` | no       | One-line explanation of what the command does      |

Guidelines for writing good examples:

- Always use the full `uvx --from <package> <binary>` form so the command works out of the box
- Prefer short, realistic commands over exhaustive flag lists
- Add multiple examples only when they demonstrate meaningfully different use cases

### Choosing a Category

Choose one existing category based on the tool's primary purpose. Categories reflect this Python
catalog; they do not need to match the JavaScript or Rust lists.

- **Development Tools** covers project generators such as `cookiecutter` and `copier`, debuggers,
  and general developer CLIs. Framework launch and server commands belong in **Web Frameworks &
  Servers**.
- **Packaging & Releases** covers dependency environments, package builds and distribution,
  versioning, and commit conventions used in release workflows, including `commitizen`.
- **Testing & Code Quality** covers test-focused workflows such as `tox` and `nox`.
  General-purpose task execution and orchestration belong in **Automation & Task Runners**.

Keep category-only reorganizations separate from adding tools. When two categories fit, explain
the main use case in the PR. Preserve existing category slugs when changing display names so
README links keep working.

### Adding a New Category

If your tool doesn't fit any existing category, add a new object to the `"categories"` array:

```json
{
  "name": "Human Readable Name",
  "slug": "url-friendly-slug",
  "tools": { ... }
}
```

Keep the slug lowercase, hyphen-separated, and consistent with the name.

## Generated README

After changing `tools.json` or `template/README.md.j2`, run:

```bash
uv run scripts/readme.py
```

Include the generated `README.md` in the same PR. Do not edit it by hand. CI regenerates
it and fails if the committed README is out of date; it does not commit or push updates.

## Pull Request Process

1. Fork the repository
2. Create a new branch for your changes
3. Edit `tools.json` to add your tool to the appropriate category
4. Run `uv run scripts/checks.py` locally to validate your changes
5. Run `uv run scripts/test_clients.py --diff origin/main --output output.log` to test newly added tools with `uvx`
6. Run `uv run scripts/readme.py` and include the generated `README.md`.
7. Make sure all checks pass
8. Create a pull request with a clear description of the tool you're adding

GitHub Actions runs fast catalog checks on relevant PRs. A separate **Validate Installs**
workflow checks newly added tools through `uvx`; it reports failures in the job summary and
artifacts without commenting on or approving the PR.

### Choosing a Pull Request Template

Use the template that best matches your change:

- [Add a new tool](https://github.com/carlosferreyra/awesome-uvx/compare/main...main?quick_pull=1&template=add-tool.md)
- [Update existing tool metadata](https://github.com/carlosferreyra/awesome-uvx/compare/main...main?quick_pull=1&template=update-tool.md)
- [Repo maintenance or refactor](https://github.com/carlosferreyra/awesome-uvx/compare/main...main?quick_pull=1&template=repo-maintenance.md)

After opening one of these links, choose your branch as the compare branch if GitHub does not select
it automatically.

If none of these fit, use the default pull request template and explain the change clearly.

## Validation Checks

Your contribution will be automatically checked for:

- Required fields (`description`, `url`, `execs`)
- Valid URL format (must start with `http://` or `https://`)
- Non-empty executable list
- Valid JSON structure
- Newly added tools can be installed and executed with `uvx`

To run the same validation locally before opening a PR:

```bash
uv run scripts/checks.py
uv run --with httpx --with jinja2 --with jsonschema python -m unittest discover -s tests -v
uv run scripts/test_clients.py --diff origin/main --output output.log
uv run scripts/readme.py
```

## Validation Workflow Structure

All three catalogs separate fast checks from installation work:

- **Validate Catalog** (`ci.yml`) runs on relevant PRs, pushes to `main`, and manual requests.
  It validates the catalog, runs maintenance-script tests, and checks generated README freshness.
  The job has a 20-minute timeout and does not install catalog packages.
- **Validate Installs** (`validate_installs.yml`) performs package installation checks separately.
  Manual runs accept an optional `base_ref`: leave it empty for the full catalog, or provide a
  Git ref to select newly added package names relative to that commit. Changes to existing
  entries and examples still need targeted maintainer validation.
- Both validation workflows use read-only repository permissions, discard checkout credentials,
  write an Actions summary even after failure, and upload available failure logs for 14 days.
  Missing/partial reports are shown as incomplete; they are not treated as successful coverage.
  Validation never approves or merges PRs and does not require permission to post comments.

UVX and Bunx run install checks automatically for relevant PRs and run a full check on the
first day of each month at 00:00 UTC. Their install jobs have a 30-minute timeout.

A green installation check is limited to the probes implemented by the ecosystem validator;
it does not prove every documented command or platform works. Use meaningful fixtures before
accepting a candidate. Job timeouts and permission failures require inspecting the logs; they
do not by themselves establish that a catalog tool is broken.

Release-metadata publication keeps this repository's existing behavior and schedule.

## Code of Conduct

Please note that this project is released with a Code of Conduct. By participating in this project
you agree to abide by its terms.

## Questions

If you have questions about contributing, please:

1. Check existing issues
2. Create a new issue if needed
3. Tag it appropriately

## License

By contributing to this project, you agree that your contributions will be licensed under the MIT
License.
