"""CLI for graph-scheduler-cpm."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from . import __version__
from .core import cpm_schedule


def build_parser():
    p = argparse.ArgumentParser(
        prog="graph-scheduler-cpm", description="Critical Path Method scheduling."
    )
    p.add_argument("problem", nargs="?", type=Path, default=None)
    p.add_argument("--json", action="store_true")
    p.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
    return p


DEMO = {
    "tasks": ["a", "b", "c", "d"],
    "durations": {"a": 2, "b": 3, "c": 1, "d": 2},
    "dependencies": {"b": ["a"], "c": ["a"], "d": ["b", "c"]},
}


def main(argv=None):
    args = build_parser().parse_args(argv)
    try:
        data = json.loads(args.problem.read_text(encoding="utf-8")) if args.problem else DEMO
        result = cpm_schedule(
            data.get("tasks", []), data.get("durations", {}), data.get("dependencies", {})
        )
        print(
            json.dumps(result, indent=2)
            if args.json
            else f"duration={result['duration']} critical={result['critical_path']}"
        )
        return 0
    except Exception as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
