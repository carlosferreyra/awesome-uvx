# Awesome UVX

<div align="center">
    <img width="500" height="350" src="https://github.com/sindresorhus/awesome/raw/main/media/logo.svg" alt="Awesome">
    <br>
    <a href="https://awesome.re">
        <img src="https://awesome.re/badge.svg" alt="Awesome">
    </a>
    <p>A collection of Python CLI tools available from UVX/PIPX.</p>
    <p>you can use this list to find useful Python CLI tools that are available for installation via UVX or
    PIPX. The list is curated and maintained by the community, so feel free to contribute by adding your
    own favorite tools.</p>
    <p>
        <img src="https://img.shields.io/github/contributors/carlosferreyra/awesome-uvx" alt="Contributors">
        <img src="https://img.shields.io/github/license/carlosferreyra/awesome-uvx" alt="License">
        <img src="https://badges.pufler.dev/visits/carlosferreyra/awesome-uvx" alt="Visits">
        <img src="https://img.shields.io/github/stars/carlosferreyra/awesome-uvx" alt="Stars">
    </p>
    <a href="https://github.com/carlosferreyra/awesome-uvx/actions/workflows/ci.yml">
        <img src="https://github.com/carlosferreyra/awesome-uvx/actions/workflows/ci.yml/badge.svg" alt="Validation and Sync">
    </a>
</div>

Inspired by <a href="https://github.com/vinta/awesome-python">awesome-python</a>,
<a href="https://github.com/carlosferreyra/awesome-bunx">awesome-bunx</a> and
<a href="https://github.com/carlosferreyra/awesome-cargo-install">awesome-cargo-install</a>.

**114 tools across 18 categories.**

## Contents


- [AI & Machine Learning](#ai-and-machine-learning) (6)
- [Data Processing & Exploration](#data-processing-and-exploration) (5)
- [Database & SQL Tools](#database-and-sql-tools) (11)
- [Development Tools](#development-tools) (7)
- [Documentation](#documentation) (4)
- [Documents & Conversion](#documents-and-conversion) (6)
- [HTTP & API Tools](#http-and-api-tools) (4)
- [Web Frameworks & Servers](#web-frameworks-and-servers) (4)
- [Testing & Code Quality](#testing-and-code-quality) (15)
- [Profiling & Performance](#profiling-and-performance) (2)
- [Packaging & Releases](#packaging-and-releases) (11)
- [Security & Auditing](#security-and-auditing) (9)
- [System & Infrastructure](#system-and-infrastructure) (5)
- [Automation & Task Runners](#automation-and-task-runners) (6)
- [Terminal & Shell Tools](#terminal-and-shell-tools) (7)
- [Media & Downloads](#media-and-downloads) (3)
- [Utilities](#utilities) (8)
- [Miscellaneous](#miscellaneous) (1)


<a id="ai-and-machine-learning"></a>

## AI & Machine Learning

| Name | Description | Executable(s) | Latest Release |
|:-----|:------------|:--------------|:--------------|
| [aider-chat](https://github.com/Aider-AI/aider) | AI pair programming in your terminal | `aider` | 0.86.2<br>2026-02-12 |
| [dvc](https://github.com/iterative/dvc) | Command-line tool for version control over data used in machine learning projects | `dvc` | 3.67.1<br>2026-03-31 |
| [llm](https://llm.datasette.io/) | Run prompts and conversations with hosted or local language models | `llm` | 0.38<br>2026-11-17 |
| [mlflow](https://github.com/mlflow/mlflow) | Open source platform for managing the end-to-end machine learning lifecycle | `mlflow` | 3.19.0<br>2026-12-21 |
| [orbi-cli](https://github.com/orbi-build/orbi) | Run a self-hosted coding agent on GitHub issues: label one ai-ready and it writes the code, opens a PR, reviews it in a separate session, merges, and tags a release | `orbi` | 0.7.93<br>2026-12-18 |
| [rote-cli](https://github.com/trevhud/rote) | Compile an AI agent skill into a typed, deterministic pipeline with per-step tests | `rote` | 0.19.4<br>2026-10-30 |


<details>
<summary>aider-chat examples</summary>

Use Python 3.12 for compatibility with pinned dependencies

```sh
uvx --python 3.12 --from aider-chat aider --help
```

</details>


<details>
<summary>llm examples</summary>

```sh
uvx --from llm llm --help
```

</details>


<details>
<summary>orbi-cli examples</summary>

Requires Python 3.14; without --python, uvx falls back to an older release

```sh
uvx --python 3.14 --from orbi-cli orbi --help
```

Show the in-progress issue, the next ready issue and the latest result per repo

```sh
uvx --python 3.14 --from orbi-cli orbi status
```

</details>


<details>
<summary>rote-cli examples</summary>

Report what a skill would compile to without emitting code

```sh
uvx --from rote-cli rote analyze ./my-skill
```

Compile a skill into a runnable Python pipeline

```sh
uvx --from rote-cli rote compile ./my-skill --runtime python --out ./build
```

</details>



<a id="data-processing-and-exploration"></a>

## Data Processing & Exploration

| Name | Description | Executable(s) | Latest Release |
|:-----|:------------|:--------------|:--------------|
| [csvkit](https://csvkit.readthedocs.io/) | Suite of command-line tools for CSV files | `csvclean`, `csvcut`, `csvformat`, `csvgrep`, `csvjoin`, `csvjson`, `csvlook`, `csvpy`, `csvsort`, `csvsql`, `csvstack`, `csvstat`, `in2csv`, `sql2csv` | 2.2.0<br>2025-12-15 |
| [genokeeper](https://github.com/genokeeper/genokeeper) | Analyse your own 30x whole-genome FASTQ on an Apple-silicon Mac: DeepVariant calls on GRCh38, each genotype graded by error rates measured on Genome in a Bottle, then ClinVar, carrier, pharmacogenomic and polygenic findings. Reads from an original DNBSEQ-T7 run only (Illumina not yet). Research and educational use only; not a medical device | `genokeeper` | 0.3.1<br>2026-12-17 |
| [jc](https://github.com/kellyjonbrazil/jc) | Convert command output and file formats to structured JSON | `jc` | 1.26.3<br>2026-11-29 |
| [jello](https://github.com/kellyjonbrazil/jello) | Filter JSON and JSON Lines using Python expressions | `jello` | 2.1.0<br>2026-12-06 |
| [visidata](https://github.com/saulpw/visidata) | Interactive multitool for exploring, analyzing, and converting datasets in the terminal | `vd`, `visidata` | 3.5.1<br>2026-12-14 |


<details>
<summary>csvkit examples</summary>

Pretty-print a CSV file as a table

```sh
uvx --from csvkit csvlook data.csv
```

Extract columns 1 and 3 from a CSV file

```sh
uvx --from csvkit csvcut -c 1,3 data.csv
```

</details>


<details>
<summary>genokeeper examples</summary>

Download the published findings of the public reference sample HG002 (about 680 MB) and write their dashboard; no genome of your own needed

```sh
uvx --python 3.14 --from genokeeper genokeeper demo
```

Requires Python 3.14; every release declares requires-python >=3.14

```sh
uvx --python 3.14 --from genokeeper genokeeper --help
```

</details>


<details>
<summary>jc examples</summary>

```sh
uvx --from jc jc --help
```

</details>


<details>
<summary>jello examples</summary>

```sh
uvx --from jello jello --help
```

</details>


<details>
<summary>visidata examples</summary>

Open a CSV file in the interactive terminal UI

```sh
uvx --from visidata vd data.csv
```

</details>



<a id="database-and-sql-tools"></a>

## Database & SQL Tools

| Name | Description | Executable(s) | Latest Release |
|:-----|:------------|:--------------|:--------------|
| [datasette](https://datasette.io/) | Explore and publish SQLite databases through a web interface | `datasette` | 0.65.7<br>2026-12-08 |
| [fake2db](https://github.com/emirozer/fake2db) | Fake2db is a fake database generator for testing purposes. | `fake2db` | 0.5.4<br>2018-02-09 |
| [harlequin](https://github.com/tconbeer/harlequin) | The SQL IDE for your terminal. A TUI for DuckDB, SQLite, Postgres, and more | `harlequin` | 2.18.0<br>2026-11-25 |
| [iredis](https://github.com/laixintao/iredis) | Iredis is a Redis terminal client with auto-completion and syntax highlighting. | `iredis` | 1.16.1<br>2026-03-27 |
| [litecli](https://litecli.com/) | Litecli is a command line interface for SQLite with auto-completion and syntax highlighting. | `litecli` | 1.17.1<br>2026-01-31 |
| [mycli](https://www.mycli.net/) | Mycli is a command line interface for MySQL with auto-completion and syntax highlighting. | `mycli` | 2.33.3<br>2026-12-19 |
| [peewee](http://docs.peewee-orm.com/) | Generate Peewee model code by introspecting existing databases | `pwiz` | 4.5.3<br>2026-10-07 |
| [pgcli](https://www.pgcli.com/) | Pgcli is a command line interface for PostgreSQL with auto-completion and syntax highlighting. | `pgcli` | 4.7.1<br>2026-09-20 |
| [sqlfluff](https://www.sqlfluff.com/) | Lint and format SQL across multiple dialects | `sqlfluff` | 4.6.1<br>2026-12-17 |
| [sqlite-utils](https://github.com/simonw/sqlite-utils) | Python CLI utility and library for manipulating SQLite databases | `sqlite-utils` | 4.4<br>2026-12-14 |
| [sqlparse](https://github.com/andialbrecht/sqlparse) | Sqlparse is a non-validating SQL parser for Python. | `sqlformat` | 0.6.1<br>2026-11-01 |


<details>
<summary>datasette examples</summary>

```sh
uvx --from datasette datasette data.db
```

</details>


<details>
<summary>peewee examples</summary>

Introspect a SQLite database and generate model code

```sh
uvx --from peewee pwiz -e sqlite mydb.db
```

</details>


<details>
<summary>sqlfluff examples</summary>

```sh
uvx --from sqlfluff sqlfluff lint --dialect sqlite query.sql
```

</details>


<details>
<summary>sqlparse examples</summary>

Reformat a SQL file with uppercase keywords and indentation

```sh
uvx --from sqlparse sqlformat --reindent --keywords upper query.sql
```

</details>



<a id="development-tools"></a>

## Development Tools

| Name | Description | Executable(s) | Latest Release |
|:-----|:------------|:--------------|:--------------|
| [cement](https://docs.builtoncement.com) | Advanced CLI Application Framework for Python | `cement` | 3.0.16<br>2026-07-13 |
| [cookiecutter](https://cookiecutter.readthedocs.io/) | Project template tool | `cookiecutter` | 2.7.1<br>2026-03-04 |
| [copier](https://copier.readthedocs.io/) | Library for rendering project templates | `copier` | 9.19.1<br>2026-10-13 |
| [ipython](https://ipython.org/) | Enhanced interactive Python shell | `ipython`, `ipython3` | 9.19.1<br>2026-11-23 |
| [jupyter-core](https://jupyter.org/) | Core functionality for Jupyter projects | `jupyter`, `jupyter-migrate`, `jupyter-troubleshoot` | 5.9.1<br>2025-10-16 |
| [pudb](https://github.com/inducer/pudb) | Full-screen, console-based visual debugger for Python | `pudb` | 2026.1<br>2026-10-13 |
| [typer](https://typer.tiangolo.com/) | Build CLI applications | `typer` | 0.29.5<br>2026-12-18 |


<details>
<summary>jupyter-core examples</summary>

Show Jupyter configuration, data, and runtime paths; Notebook is a separate application

```sh
uvx --from jupyter-core jupyter --paths
```

</details>



<a id="documentation"></a>

## Documentation

| Name | Description | Executable(s) | Latest Release |
|:-----|:------------|:--------------|:--------------|
| [markdown](https://python-markdown.github.io/) | Python implementation of Markdown | `markdown_py` | 3.11.4<br>2026-11-25 |
| [packready](https://github.com/Foxy9795/packready) | Check documentation folders for missing linked files and images before going offline | `packready` | 0.4.0<br>2026-12-19 |
| [pdoc](https://pdoc.dev/) | Auto-generate API documentation for Python projects | `pdoc` | 16.0.0<br>2025-10-27 |
| [sphinx](https://www.sphinx-doc.org/) | Build project and API documentation in multiple output formats | `sphinx-apidoc`, `sphinx-autogen`, `sphinx-build`, `sphinx-quickstart` | 9.2.0<br>2026-10-21 |


<details>
<summary>markdown examples</summary>

Convert a Markdown file to HTML

```sh
uvx --from markdown markdown_py README.md > README.html
```

</details>


<details>
<summary>packready examples</summary>

Inspect a bundled field guide with broken references

```sh
uvx packready scan --sample
```

</details>


<details>
<summary>sphinx examples</summary>

```sh
uvx --from sphinx sphinx-build -b html docs docs/_build/html
```

</details>



<a id="documents-and-conversion"></a>

## Documents & Conversion

| Name | Description | Executable(s) | Latest Release |
|:-----|:------------|:--------------|:--------------|
| [easyocr](https://www.jaided.ai/easyocr/) | Ready-to-use OCR with 80+ languages supported | `easyocr` | 1.7.2<br>2024-09-24 |
| [html2text](https://github.com/Alir3z4/html2text/) | Convert HTML to Markdown-formatted text | `html2text` | 2025.4.15<br>2025-04-15 |
| [img2pdf](https://pypi.org/project/img2pdf/) | Convert raster images to PDF without unnecessary re-encoding | `img2pdf` | 0.6.3<br>2025-11-05 |
| [markitdown](https://github.com/microsoft/markitdown) | Convert documents and other file formats to Markdown | `markitdown` | 0.1.10<br>2026-12-03 |
| [ocrmypdf](https://ocrmypdf.readthedocs.io/) | Add a searchable OCR text layer to scanned PDF files | `ocrmypdf` | 17.15.1<br>2026-12-06 |
| [textract](https://textract.readthedocs.io/) | Extract text from various document formats | `textract` | 2.1.0<br>2026-09-01 |


<details>
<summary>img2pdf examples</summary>

```sh
uvx --from img2pdf img2pdf photo.jpg -o photos.pdf
```

</details>


<details>
<summary>markitdown examples</summary>

Convert a document with optional format dependencies installed

```sh
uvx --from "markitdown[all]" markitdown document.docx -o document.md
```

</details>


<details>
<summary>ocrmypdf examples</summary>

```sh
uvx --from ocrmypdf ocrmypdf scanned.pdf searchable.pdf
```

</details>



<a id="http-and-api-tools"></a>

## HTTP & API Tools

| Name | Description | Executable(s) | Latest Release |
|:-----|:------------|:--------------|:--------------|
| [httpie](https://httpie.io/) | User-friendly command-line HTTP client | `http`, `httpie`, `https` | 3.2.4<br>2024-11-01 |
| [mitmproxy](https://github.com/mitmproxy/mitmproxy) | Free and open source interactive HTTPS proxy for penetration testers and software developers | `mitmproxy`, `mitmdump`, `mitmweb` | 12.3.2<br>2026-12-15 |
| [posting](https://posting.sh/) | Terminal HTTP client with saved request collections and OpenAPI imports | `posting` | 2.11.1<br>2026-10-05 |
| [websockets](https://github.com/aaugustin/websockets) | Library for building WebSocket servers and clients | `websockets` | 17.4<br>2026-10-30 |


<details>
<summary>httpie examples</summary>

Make a GET request and pretty-print the response

```sh
uvx --from httpie http GET https://httpbin.org/get
```

Send a POST request with a JSON body field

```sh
uvx --from httpie http POST https://httpbin.org/post name=alice
```

</details>


<details>
<summary>posting examples</summary>

Launch the terminal HTTP client with Python 3.13

```sh
uvx --python 3.13 --from posting posting
```

</details>



<a id="web-frameworks-and-servers"></a>

## Web Frameworks & Servers

| Name | Description | Executable(s) | Latest Release |
|:-----|:------------|:--------------|:--------------|
| [django](https://www.djangoproject.com/) | High-level Python web framework | `django-admin` | 6.1.4<br>2026-12-02 |
| [fastapi[standard]](https://fastapi.tiangolo.com/) | Modern, fast web framework for building APIs | `fastapi` | 0.168.4<br>2026-12-21 |
| [flask](https://flask.palletsprojects.com/) | Lightweight WSGI web application framework | `flask` | 3.1.3<br>2026-02-19 |
| [uvicorn](https://www.uvicorn.org/) | Lightning-fast ASGI server | `uvicorn` | 0.58.0<br>2026-12-16 |


<details>
<summary>django examples</summary>

Create a new Django project scaffold

```sh
uvx --from django django-admin startproject myproject
```

</details>



<a id="testing-and-code-quality"></a>

## Testing & Code Quality

| Name | Description | Executable(s) | Latest Release |
|:-----|:------------|:--------------|:--------------|
| [black](https://github.com/psf/black) | The uncompromising Python code formatter | `black` | 26.12.0<br>2026-12-06 |
| [check-jsonschema](https://check-jsonschema.readthedocs.io/) | Validate JSON and YAML files against JSON Schema | `check-jsonschema` | 0.40.0<br>2026-11-28 |
| [coverage](https://coverage.readthedocs.io/) | Code coverage measurement | `coverage`, `coverage3` | 7.18.0<br>2026-11-29 |
| [deptry](https://deptry.com/) | Check Python projects for dependency declaration issues | `deptry` | 0.25.1<br>2026-03-18 |
| [mypy](https://mypy.readthedocs.io/) | Optional static typing for Python | `mypy` | 2.5.0<br>2026-12-16 |
| [nox](https://nox.thea.codes/) | Flexible test automation | `nox`, `tox-to-nox` | 2026.10.20<br>2026-10-20 |
| [pre-commit](https://github.com/pre-commit/pre-commit) | Framework for managing and maintaining multi-language git hooks | `pre-commit` | 4.7.0<br>2026-10-12 |
| [pyright](https://github.com/microsoft/pyright) | Static type checker for Python | `pyright`, `pyright-langserver`, `pyright-python`, `pyright-python-langserver` | 1.1.414<br>2026-09-10 |
| [pytest](https://docs.pytest.org/) | Testing framework | `pytest`, `py.test` | 9.2.0<br>2026-10-27 |
| [ruff](https://github.com/astral-sh/ruff) | An extremely fast Python linter | `ruff` | 0.17.8<br>2026-12-17 |
| [schemathesis](https://schemathesis.readthedocs.io/) | Property-based testing for APIs | `schemathesis`, `st` | 4.36.4<br>2026-12-19 |
| [tavern](https://github.com/taverntesting/tavern) | pytest plugin, command-line tool, and Python library for automated testing of APIs | `tavern-ci` | 4.0.2<br>2026-12-20 |
| [tox](https://tox.wiki/) | Automate and standardize testing | `tox` | 4.71.1<br>2026-12-19 |
| [ty](https://github.com/astral-sh/ty) | An extremely fast Python type checker and language server | `ty` | 1.5.0<br>2026-12-17 |
| [vulture](https://github.com/jendrikseipp/vulture) | Find unused code in Python projects | `vulture` | 2.16<br>2026-03-25 |


<details>
<summary>check-jsonschema examples</summary>

Validate data.json against a local JSON Schema

```sh
uvx --from check-jsonschema check-jsonschema --schemafile schema.json data.json
```

</details>


<details>
<summary>deptry examples</summary>

```sh
uvx --from deptry deptry .
```

</details>


<details>
<summary>vulture examples</summary>

```sh
uvx --from vulture vulture src
```

</details>



<a id="profiling-and-performance"></a>

## Profiling & Performance

| Name | Description | Executable(s) | Latest Release |
|:-----|:------------|:--------------|:--------------|
| [memray](https://github.com/bloomberg/memray) | Track Python memory allocations and generate profiling reports | `memray` | 1.21.0<br>2026-11-26 |
| [scalene](https://github.com/plasma-umass/scalene) | Profile CPU, GPU, and memory usage in Python programs | `scalene` | 2.4.0<br>2026-10-23 |


<details>
<summary>memray examples</summary>

```sh
uvx --from memray memray run script.py
```

</details>


<details>
<summary>scalene examples</summary>

```sh
uvx --from scalene scalene script.py
```

</details>



<a id="packaging-and-releases"></a>

## Packaging & Releases

| Name | Description | Executable(s) | Latest Release |
|:-----|:------------|:--------------|:--------------|
| [bump-my-version](https://callowayproject.github.io/bump-my-version/) | Update version numbers across project files | `bump-my-version` | 1.8.8<br>2026-12-12 |
| [commitizen](https://commitizen-tools.github.io/commitizen/) | Standardize commit messages, version bumps, and changelogs | `cz`, `git-cz` | 4.20.6<br>2026-12-21 |
| [pipx](https://pypa.github.io/pipx/) | Install and run Python applications in isolated environments | `pipx` | 1.22.0<br>2026-12-19 |
| [poetry](https://python-poetry.org/) | Python packaging and dependency management | `poetry` | 2.5.3<br>2026-12-08 |
| [py2app](https://py2app.readthedocs.io/) | Create standalone Mac OS X applications | `py2applet` | 0.28.10<br>2026-02-13 |
| [pyarmor](https://pyarmor.dashingsoft.com/) | Tool for obfuscating Python scripts | `pyarmor`, `pyarmor-7`, `pyarmor-8`, `pyarmor-auth` | 9.3.2<br>2026-12-18 |
| [pyinstaller](https://www.pyinstaller.org/) | Convert Python programs into stand-alone executables | `pyi-archive_viewer`, `pyi-bindepend`, `pyi-grab_version`, `pyi-makespec`, `pyi-set_version`, `pyinstaller` | 6.22.3<br>2026-09-12 |
| [shiv](https://github.com/linkedin/shiv) | Build fully self-contained Python zipapps | `shiv`, `shiv-info` | 1.0.8<br>2024-11-01 |
| [uv](https://github.com/astral-sh/uv) | Extremely fast Python package installer and resolver, written in Rust | `uv` | 0.14.0<br>2026-12-17 |
| [uv-upsync](https://github.com/pivoshenko/uv-upsync) | uv-upsync is a uv-native tool for automated dependency updates and version bumping in pyproject.toml | `uv-upsync` | 2.5.1<br>2026-12-13 |
| [wheelgap](https://github.com/wheelgap/wheelgap) | Find dependencies in a lockfile that have no prebuilt wheel for your target platform (ARM, Alpine, Windows ARM, free-threaded Python) | `wheelgap` | 0.19.0<br>2026-12-06 |


<details>
<summary>bump-my-version examples</summary>

```sh
uvx --from bump-my-version bump-my-version --help
```

</details>


<details>
<summary>commitizen examples</summary>

```sh
uvx --from commitizen cz --help
```

</details>


<details>
<summary>py2app examples</summary>

Generate a setup.py for bundling a script into a Mac app

```sh
uvx --from py2app py2applet --make-setup myscript.py
```

</details>


<details>
<summary>pyinstaller examples</summary>

Bundle a script into a single standalone executable

```sh
uvx --from pyinstaller pyinstaller --onefile myscript.py
```

</details>


<details>
<summary>wheelgap examples</summary>

```sh
uvx wheelgap numpy psycopg2 -p 3.13 -t linux-aarch64,musl-x86_64
```

</details>



<a id="security-and-auditing"></a>

## Security & Auditing

| Name | Description | Executable(s) | Latest Release |
|:-----|:------------|:--------------|:--------------|
| [bandit](https://bandit.readthedocs.io/) | Scan Python source code for common security issues | `bandit`, `bandit-baseline`, `bandit-config-generator` | 1.9.4<br>2026-02-25 |
| [detect-secrets](https://github.com/Yelp/detect-secrets) | Enterprise-friendly CLI for auditing, detecting, and preventing secrets in code | `detect-secrets` | 1.5.0<br>2024-05-06 |
| [fsociety](https://github.com/fsociety-team/fsociety) | Modular penetration testing framework | `fsociety` | 3.2.9<br>2023-06-16 |
| [iotaudit](https://github.com/emirmrkaljevic/iotaudit) | Audit your own smart home devices: who they talk to, unencrypted traffic, open ports, default passwords, known CVEs and UPnP port forwards, with an A to F grade and an HTML report | `iotaudit` | 0.1.50<br>2026-12-21 |
| [pip-audit](https://github.com/pypa/pip-audit) | Audit Python dependencies for known vulnerabilities | `pip-audit` | 2.10.1<br>2026-06-10 |
| [scapy](https://scapy.net/) | Packet manipulation program | `scapy` | 2.8.0<br>2026-10-02 |
| [sqlmap](https://sqlmap.org/) | Automatic SQL injection and database takeover tool | `sqlmap` | 1.10.12<br>2026-12-03 |
| [uncompyle6](https://github.com/rocky/python-uncompyle6) | Native Python cross-version decompiler that translates Python bytecode back into equivalent Python source code | `uncompyle6` | 3.9.3<br>2025-09-29 |
| [zizmor](https://docs.zizmor.sh/) | Find security problems in GitHub Actions workflows | `zizmor` | 1.33.1<br>2026-11-22 |


<details>
<summary>bandit examples</summary>

```sh
uvx --from bandit bandit -r src
```

</details>


<details>
<summary>iotaudit examples</summary>

Grade every device seen in an existing packet capture, no root needed

```sh
uvx --from iotaudit iotaudit analyze capture.pcap
```

</details>


<details>
<summary>pip-audit examples</summary>

```sh
uvx --from pip-audit pip-audit -r requirements.txt
```

</details>


<details>
<summary>zizmor examples</summary>

Analyze local workflows without network access; online-only checks are omitted

```sh
uvx --from zizmor zizmor --offline .
```

</details>



<a id="system-and-infrastructure"></a>

## System & Infrastructure

| Name | Description | Executable(s) | Latest Release |
|:-----|:------------|:--------------|:--------------|
| [ansible](https://www.ansible.com/) | Automation tool for IT infrastructure | `ansible-community` | 15.1.0<br>2026-12-01 |
| [awscli](https://aws.amazon.com/cli/) | Official command-line interface for Amazon Web Services | `aws` | 1.46.3<br>2026-11-05 |
| [bpytop](https://github.com/aristocratos/bpytop) | Resource monitor that shows usage and stats for processor, memory, disks, network, and processes | `bpytop` | 1.0.68<br>2021-12-22 |
| [glances](https://github.com/nicolargo/glances) | Cross-platform monitoring tool with curses or Web based interface | `glances` | 5.0.0<br>2026-12-05 |
| [platformio](https://github.com/platformio/platformio-core) | Open source ecosystem for IoT development with cross-platform IDE and unified debugger | `platformio`, `pio` | 6.2.0<br>2026-09-05 |


<details>
<summary>ansible examples</summary>

Check the installed Ansible community version

```sh
uvx --from ansible ansible-community --version
```

</details>



<a id="automation-and-task-runners"></a>

## Automation & Task Runners

| Name | Description | Executable(s) | Latest Release |
|:-----|:------------|:--------------|:--------------|
| [celery](https://docs.celeryq.dev/) | Distributed task queue | `celery` | 5.7.0<br>2026-11-05 |
| [invoke](https://github.com/pyinvoke/invoke) | Tool for managing shell-oriented subprocesses and organizing executable Python code into CLI-invokable tasks | `invoke`, `inv` | 3.0.3<br>2026-04-07 |
| [plan](https://github.com/fengsp/plan) | Crontab file manager | `plan-quickstart` | 0.5<br>2015-02-16 |
| [prefect](https://www.prefect.io/) | Workflow management system | `prefect` | 3.9.8<br>2026-12-10 |
| [rq](https://python-rq.org/) | Simple job queues for Python | `rq`, `rqinfo`, `rqworker` | 3.1.0<br>2026-12-10 |
| [trapyze](https://kapistyn.github.io/trapyze/) | Desktop launcher and scheduler for Python scripts, with a settings window per script, plans, a key vault and run history | `trapyze` | 0.23.1<br>2026-11-26 |


<details>
<summary>trapyze examples</summary>

Open the traPYze desktop in its own window

```sh
uvx --from "trapyze[desktop]" trapyze open
```

First time only: create the traPYze home folder with its example scripts

```sh
uvx --from trapyze trapyze init
```

List your tools from the terminal

```sh
uvx --from trapyze trapyze list
```

</details>



<a id="terminal-and-shell-tools"></a>

## Terminal & Shell Tools

| Name | Description | Executable(s) | Latest Release |
|:-----|:------------|:--------------|:--------------|
| [asciinema](https://asciinema.org) | Terminal session recorder | `asciinema` | 2.4.0<br>2023-10-23 |
| [doitlive](https://doitlive.readthedocs.io/) | Tool for live presentations in the terminal | `doitlive` | 5.2.1<br>2026-02-16 |
| [rich-cli](https://github.com/Textualize/rich-cli) | Render rich text, Markdown, JSON, and syntax-highlighted code in the terminal | `rich` | 1.8.1<br>2025-07-04 |
| [termtosvg](https://github.com/nbedos/termtosvg) | Record terminal sessions as SVG animations | `termtosvg` | 1.1.0<br>2020-01-18 |
| [thefuck](https://github.com/nvbn/thefuck) | Magnificent application that corrects your previous console command | `thefuck`, `fuck` | 3.32<br>2022-01-02 |
| [tmuxp](https://tmuxp.git-pull.com) | tmux session manager — save and load tmux sessions via config files | `tmuxp` | 1.84.0<br>2026-11-29 |
| [xonsh](https://xon.sh/) | Python-powered shell | `xonsh`, `xonsh-cat`, `xonsh-uname`, `xonsh-uptime` | 0.25.0<br>2026-10-22 |


<details>
<summary>asciinema examples</summary>

Record a terminal session to a .cast file

```sh
uvx asciinema rec demo.cast
```

Play back a recorded terminal session

```sh
uvx asciinema play demo.cast
```

Upload a recording to asciinema.org

```sh
uvx asciinema upload demo.cast
```

</details>


<details>
<summary>termtosvg examples</summary>

Record a terminal session and save as SVG animation

```sh
uvx termtosvg demo.svg
```

Record with a window frame template at 80x20 geometry

```sh
uvx termtosvg --template window_frame --screen-geometry 80x20 demo.svg
```

Record a single command output as SVG

```sh
uvx termtosvg -c "ls -la" demo.svg
```

</details>


<details>
<summary>tmuxp examples</summary>

Load a tmux session from a YAML config file

```sh
uvx tmuxp load mysession.yaml
```

</details>



<a id="media-and-downloads"></a>

## Media & Downloads

| Name | Description | Executable(s) | Latest Release |
|:-----|:------------|:--------------|:--------------|
| [streamlink](https://github.com/streamlink/streamlink) | CLI utility that pipes video streams from various services into a video player | `streamlink` | 8.6.3<br>2026-10-29 |
| [youtube-dl](https://youtube-dl.org/) | Download videos from YouTube and other video sites | `youtube-dl` | 2021.12.17<br>2021-12-16 |
| [yt-dlp](https://github.com/yt-dlp/yt-dlp) | Feature-rich audio/video downloader supporting thousands of sites — actively maintained fork of youtube-dl | `yt-dlp` | 2026.12.12<br>2026-12-13 |


<details>
<summary>yt-dlp examples</summary>

Download a YouTube video

```sh
uvx yt-dlp https://www.youtube.com/watch?v=dQw4w9WgXcQ
```

Extract audio as MP3; requires external ffmpeg and ffprobe binaries. Site support may also require a supported JavaScript runtime and yt-dlp-ejs

```sh
uvx yt-dlp -x --audio-format mp3 https://www.youtube.com/watch?v=dQw4w9WgXcQ
```

</details>



<a id="utilities"></a>

## Utilities

| Name | Description | Executable(s) | Latest Release |
|:-----|:------------|:--------------|:--------------|
| [faker](https://faker.readthedocs.io/) | Generator for fake data | `faker` | 40.83.0<br>2026-12-17 |
| [howdoi](https://github.com/gleitz/howdoi) | Instant coding answers via the command line | `howdoi` | 2.0.20<br>2022-10-03 |
| [magic-wormhole](https://github.com/magic-wormhole/magic-wormhole) | Tool to get things from one computer to another, safely | `wormhole` | 0.25.0<br>2026-11-26 |
| [pyclean](https://github.com/bittner/pyclean) | Pure Python cross-platform pycache cleaner | `pyclean` | 3.7.0<br>2026-05-23 |
| [qrcode](https://github.com/lincolnloop/python-qrcode) | Pure Python QR Code generator | `qr` | 8.3.1<br>2026-12-16 |
| [shortuuid](https://github.com/skorokithakis/shortuuid) | Generator for concise, unambiguous, URL-safe UUIDs | `shortuuid` | 1.0.13<br>2024-03-11 |
| [speedtest-cli](https://github.com/sivel/speedtest-cli) | Command line interface for testing internet bandwidth using speedtest.net | `speedtest-cli` | 2.1.3<br>2021-04-08 |
| [unp](https://github.com/mitsuhiko/unp) | Command line tool that can unpack archives | `unp` | 0.3<br>2014-08-24 |


<details>
<summary>magic-wormhole examples</summary>

Send a file to another computer via a one-time code

```sh
uvx --from magic-wormhole wormhole send myfile.txt
```

Receive a file using the one-time code from the sender

```sh
uvx --from magic-wormhole wormhole receive
```

</details>


<details>
<summary>qrcode examples</summary>

Generate a QR code from a URL

```sh
echo 'https://example.com' | uvx --from qrcode qr
```

</details>



<a id="miscellaneous"></a>

## Miscellaneous

| Name | Description | Executable(s) | Latest Release |
|:-----|:------------|:--------------|:--------------|
| [carlosferreyra](https://github.com/carlosferreyra/carlosferreyra) | Interactive CLI business card for Carlos Ferreyra | `carlosferreyra` | 1.2.17<br>2026-10-04 |


<details>
<summary>carlosferreyra examples</summary>

Open GitHub profile directly

```sh
uvx carlosferreyra --open github
```

</details>




## Contributing

Feel free to contribute by opening a pull request with your favorite Python CLI tools that can be
installed via UVX or PIPX!
Please make sure to follow the <a href="CONTRIBUTING.md">contribution guidelines</a> and adhere to the <a href="CODE_OF_CONDUCT.md">code of conduct</a>.
Please also check the <a href="https://github.com/carlosferreyra/awesome-uvx/issues">issues</a> for any open issues or discussions related to the project.

## License

This project is licensed under the MIT License - see the <a href="LICENSE">LICENSE</a> file for details.