"""dvt — dbt Visualisation Tool. Renders dbt run timings as a Gantt chart."""
from __future__ import annotations

import argparse
import json
import webbrowser
from pathlib import Path

import pandas as pd
import plotly.express as px
import plotly.io as pio

from . import __version__


def _format_duration(seconds: float) -> str:
    if seconds < 60:
        return f"{seconds:.2f} seconds"
    return f"{seconds / 60:.2f} minutes"


def _load_results(path: Path) -> pd.DataFrame:
    with path.open() as f:
        data = json.load(f)

    rows = []
    for result in data.get("results", []):
        execute = next((t for t in result.get("timing", []) if t.get("name") == "execute"), None)
        if not execute:
            continue
        start = pd.to_datetime(execute["started_at"])
        end = pd.to_datetime(execute["completed_at"])
        model_name = result["unique_id"].split(".")[-1]
        rows.append({
            "m": result["unique_id"],
            "s": start,
            "e": end,
            "t": result["thread_id"],
            "prefix": model_name.split("_", 1)[0],
            "duration": _format_duration((end - start).total_seconds()),
            "start_str": start.strftime("%Y-%m-%d %H:%M:%S"),
            "end_str": end.strftime("%Y-%m-%d %H:%M:%S"),
        })

    return pd.DataFrame(rows)


def _build_chart(df: pd.DataFrame):
    total = _format_duration((df["e"].max() - df["s"].min()).total_seconds())
    fig = px.timeline(
        df, x_start="s", x_end="e", y="t", color="prefix",
        hover_data=["m", "duration", "start_str", "end_str"],
        labels={"m": "Model", "t": "Thread", "prefix": "Prefix",
                "duration": "Duration", "start_str": "Start", "end_str": "End"},
    )
    fig.update_layout(
        title=(
            f"<b>dbt Model Execution Timeline</b> – "
            f"run duration: <b>{total}</b>, models built: <b>{len(df)}</b>"
        ),
        xaxis_title="Time",
        yaxis_title="Thread",
    )
    fig.update_yaxes(categoryorder="array", categoryarray=sorted(df["t"].unique(), reverse=True))
    fig.update_traces(hovertemplate="<br>".join([
        "Model: %{customdata[0]}",
        "Thread: %{y}",
        "Start: %{customdata[2]}",
        "End: %{customdata[3]}",
        "Duration: %{customdata[1]}",
        "<extra></extra>",
    ]))
    return fig


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="dvt",
        description="dbt Visualisation Tool — render dbt run timings as a Gantt chart.",
    )
    parser.add_argument(
        "-i", "--input", default="target/run_results.json",
        help="path to dbt's run_results.json (default: %(default)s)",
    )
    parser.add_argument(
        "-o", "--output", default="target/run_results_timeline.html",
        help="path to write the HTML timeline (default: %(default)s)",
    )
    parser.add_argument(
        "--no-open", action="store_true",
        help="don't open the chart in a browser after writing",
    )
    parser.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
    args = parser.parse_args(argv)

    input_path = Path(args.input)
    if not input_path.exists():
        parser.error(f"{input_path} not found — run `dbt run` first, or pass --input.")

    df = _load_results(input_path)
    if df.empty:
        parser.error("no model execute timings found in run_results.json.")

    output_path = Path(args.output)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    pio.write_html(_build_chart(df), file=str(output_path), auto_open=False)
    print(f"timeline written to {output_path}")

    if not args.no_open:
        webbrowser.open(output_path.resolve().as_uri())

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
