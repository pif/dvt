# dvt — dbt Visualisation Tool

Visualize the timeline of your [dbt](https://www.getdbt.com/) runs. 

- Generates an HTML page in `target/` directory with the timeline of your run.
- Helps spot run bottlenecks, long-running models, and where to spend most of your time optimising things.

## Install

```bash
pip install dbt-dvt
```

## Usage

From inside a dbt project:

```bash
dbt run     # produces target/run_results.json
dvt         # writes & opens target/run_results_timeline.html
```

### Options

```
-i, --input PATH    path to run_results.json (default: target/run_results.json)
-o, --output PATH   where to write the HTML (default: target/run_results_timeline.html)
--no-open           don't open the chart in a browser
--version
```

## Development

```bash
pip install -e .
dvt --help
```

To cut a release: bump `version` in `pyproject.toml` and `src/dbt_dvt/__init__.py`,
tag `vX.Y.Z`, push the tag — GitHub Actions builds and publishes to PyPI via
[trusted publishing](https://docs.pypi.org/trusted-publishers/).
