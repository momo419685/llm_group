"""
LangSmith evaluation runner for the trading agents pipeline.

Usage:
  LS_API_KEY=... LS_TRACING=true LS_PROJECT="llm_group-eval" \
  python eval_langsmith.py --ticker AAPL --date 2025-03-15 --runs 3 --debug

Environment variables:
  - LS_API_KEY: LangSmith API key
  - LS_TRACING: Set to "true" to enable tracing
  - LS_PROJECT: Project name in LangSmith (default: llm_group)
  - LANGCHAIN_TRACING_V2: Alternative flag for tracing (true/false)
  - LANGCHAIN_ENDPOINT: Optional custom endpoint
"""

import os
import json
import argparse
from pathlib import Path
from datetime import datetime

# Ensure local imports work when executed directly
import sys
sys.path.insert(0, str(Path(__file__).parent))

from trading_graph import create_trading_graph


def enable_langsmith(project: str):
    """Enable LangSmith tracing via environment variables."""
    os.environ.setdefault("LANGCHAIN_TRACING_V2", "true")
    os.environ.setdefault("LANGCHAIN_PROJECT", project)
    # Accept both LS_* and LANGCHAIN_* naming
    if os.getenv("LS_TRACING"):
        os.environ["LANGCHAIN_TRACING_V2"] = "true" if os.getenv("LS_TRACING").lower() == "true" else "false"
    if os.getenv("LS_PROJECT"):
        os.environ["LANGCHAIN_PROJECT"] = os.getenv("LS_PROJECT")
    if os.getenv("LS_API_KEY") and not os.getenv("LANGCHAIN_API_KEY"):
        os.environ["LANGCHAIN_API_KEY"] = os.getenv("LS_API_KEY")


def run_single(ticker: str, date: str, debug: bool):
    graph = create_trading_graph(debug=debug)
    result = graph.analyze(ticker=ticker, date=date)
    return result


def main():
    parser = argparse.ArgumentParser(description="Run LangSmith-traced evaluations")
    parser.add_argument("--ticker", type=str, default="AAPL")
    parser.add_argument("--date", type=str, default=None)
    parser.add_argument("--runs", type=int, default=1, help="Number of repeated runs")
    parser.add_argument("--project", type=str, default="llm_group", help="LangSmith project name")
    parser.add_argument("--debug", action="store_true")
    args = parser.parse_args()

    enable_langsmith(args.project)

    analysis_date = args.date or datetime.now().strftime("%Y-%m-%d")

    outputs = []
    for i in range(args.runs):
        print(f"\n[Run {i+1}/{args.runs}] {args.ticker} @ {analysis_date}")
        try:
            result = run_single(args.ticker, analysis_date, args.debug)
            outputs.append(result)
        except Exception as e:
            print(f"Run {i+1} failed: {e}")

    # Save all runs
    out_dir = Path("eval_outputs")
    out_dir.mkdir(exist_ok=True)
    out_path = out_dir / f"eval_{args.ticker}_{analysis_date}_{args.runs}runs.json"
    with out_path.open("w") as f:
        json.dump(outputs, f, indent=2)
    print(f"\nSaved {len(outputs)} runs to {out_path}")

    print("\nLangSmith tracing is enabled. Visit https://smith.langchain.com to view runs.")


if __name__ == "__main__":
    main()


