"""Command-line interface."""
from __future__ import annotations

import argparse
import json
from pathlib import Path

from .planner import plan_script
from .project import init_project
from .qa import run_qa


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="anim-director", description="Animation Director Agent")
    commands = parser.add_subparsers(dest="command", required=True)

    init_cmd = commands.add_parser("init", help="Create a production project")
    init_cmd.add_argument("path", type=Path)
    init_cmd.add_argument("--title", default="Untitled Animation")

    plan_cmd = commands.add_parser("plan", help="Break a script into storyboard shots")
    plan_cmd.add_argument("project", type=Path)
    plan_cmd.add_argument("--script", required=True, type=Path)

    qa_cmd = commands.add_parser("qa", help="Run pre-render project checks")
    qa_cmd.add_argument("project", type=Path)
    return parser


def main() -> None:
    args = build_parser().parse_args()
    if args.command == "init":
        manifest = init_project(args.path, args.title)
        print(json.dumps({"status": "created", "project_id": manifest.project_id, "path": str(args.path.resolve())}, ensure_ascii=False, indent=2))
    elif args.command == "plan":
        manifest = plan_script(args.project, args.script)
        print(json.dumps({
            "status": "planned",
            "shots": len(manifest.shots),
            "estimated_duration_seconds": manifest.metadata.get("estimated_duration_seconds", 0),
        }, ensure_ascii=False, indent=2))
    elif args.command == "qa":
        report = run_qa(args.project)
        print(json.dumps(report, ensure_ascii=False, indent=2))
        if report["status"] != "PASS":
            raise SystemExit(2)


if __name__ == "__main__":
    main()
