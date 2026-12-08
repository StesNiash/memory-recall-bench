from __future__ import annotations

import argparse
import os
from pathlib import Path

from .llm import LLMClient, LLMConfig
from .llm_pipeline import LLM_STRATEGIES, run_llm_benchmark, save_llm_report


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Run the memory recall benchmark with a real LLM")
    parser.add_argument("--cases", default="cases/recall_cases.yaml")
    parser.add_argument("--json", default="results/llm_results.json")
    parser.add_argument("--markdown", default="results/llm_results.md")
    parser.add_argument("--limit", type=int, default=None)
    parser.add_argument("--model", default=os.getenv("LLM_MODEL", "deepseek-chat"))
    parser.add_argument("--base-url", default=os.getenv("OPENAI_BASE_URL", "https://api.deepseek.com/v1"))
    parser.add_argument("--max-rounds", type=int, default=3)
    parser.add_argument(
        "--strategies",
        default=",".join(LLM_STRATEGIES),
        help="Comma-separated strategy names",
    )
    return parser


def main() -> None:
    args = build_parser().parse_args()
    api_key = os.getenv("OPENAI_API_KEY") or os.getenv("LLM_API_KEY")
    if not api_key:
        raise SystemExit("Set OPENAI_API_KEY or LLM_API_KEY in the environment. Do not commit it.")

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

    client = LLMClient(
        LLMConfig(
            api_key=api_key,
            base_url=args.base_url,
            model=args.model,
        )
    )
    selected = tuple(
        value.strip()
        for value in args.strategies.split(",")
        if value.strip()
    )
    report = run_llm_benchmark(
        cases_path,
        client,
        limit=args.limit,
        strategies=selected,
        max_rounds=args.max_rounds,
    )
    save_llm_report(report, json_path, markdown_path)
    print(f"Wrote {json_path}")
    print(f"Wrote {markdown_path}")


if __name__ == "__main__":
    main()
