from __future__ import annotations

import argparse
from pathlib import Path

from .evaluate import run_benchmark, save_report


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Run the memory recall benchmark")
    parser.add_argument(
        "--cases",
        default="cases/recall_cases.yaml",
        help="Path to the YAML cases file",
    )
    parser.add_argument(
        "--json",
        default="results/results.json",
        help="Path for the JSON report",
    )
    parser.add_argument(
        "--markdown",
        default="results/results.md",
        help="Path for the Markdown report",
    )
    return parser


def main() -> None:
    args = build_parser().parse_args()
    root = Path(__file__).resolve().parents[2]
    cases_path = Path(args.cases)
    if not cases_path.is_absolute():
        cases_path = root / cases_path
    json_path = Path(args.json)
    if not json_path.is_absolute():
        json_path = root / json_path
    markdown_path = Path(args.markdown)
    if not markdown_path.is_absolute():
        markdown_path = root / markdown_path

    report = run_benchmark(cases_path)
    save_report(report, json_path, markdown_path)
    print(f"Wrote {json_path}")
    print(f"Wrote {markdown_path}")


if __name__ == "__main__":
    main()
