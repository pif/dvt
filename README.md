# dvt = dbt Visualisation Tool

Visualize the timeline of your [dbt](https://www.getdbt.com/) runs. 

![dvt output screenshot](https://raw.githubusercontent.com/pif/dvt/refs/heads/master/dvt-demo.png)

- just run `dvt` after `dbt run/test/build`
- generates an HTML page in `target/` directory with the timeline of your run and opens it immediately
- helps spot run bottlenecks, long-running models, and where to spend most of your time optimising things
- colorize executions by type (models/tests/ops), path (staging/abc, marts/), prefix (stg_, int_, mart_)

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
-m, --manifest      path to dbt's manifest.json (optional; unlocks folder/materialization color modes;
                    auto-detected next to the input when omitted)
--no-open           don't open the chart in a browser
--static            produce a single self-contained HTML with plotly.js embedded 
--version
```

### Tips

- Drag a region on the chart to zoom in; double-click to reset.
- Hover any bar — or any row in the table — and the matching entry highlights on both sides.
