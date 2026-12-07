"""Pre-render project validation; does not pretend to inspect unrendered frames."""
from __future__ import annotations

from pathlib import Path
from .models import ProjectManifest


def run_qa(project_dir: Path) -> dict:
    project_dir = project_dir.expanduser().resolve()
    manifest_path = project_dir / "project.json"
    issues: list[str] = []
    checks: dict[str, bool] = {
        "project_manifest_exists": manifest_path.is_file(),
        "source_script_exists": (project_dir / "script" / "source.txt").is_file(),
        "storyboard_exists": (project_dir / "storyboard" / "shots.json").is_file(),
    }
    if not manifest_path.is_file():
        issues.append("Missing project.json")
        shots = []
    else:
        manifest = ProjectManifest.load(manifest_path)
        shots = manifest.shots
        checks["has_shots"] = len(shots) > 0
        if not shots:
            issues.append("No shots planned")
        checks["all_shots_have_narration"] = all(bool(s.narration.strip()) for s in shots)
        if not checks["all_shots_have_narration"]:
            issues.append("One or more shots have empty narration")
        checks["all_shots_have_positive_duration"] = all(s.duration_seconds > 0 for s in shots)
        if not checks["all_shots_have_positive_duration"]:
            issues.append("One or more shots have invalid duration")

    passed = all(checks.values())
    report = {
        "stage": "pre_render",
        "status": "PASS" if passed else "FAIL",
        "checks": checks,
        "shot_count": len(shots),
        "issues": issues,
        "note": "Visual continuity, lip-sync, and encoded-media checks run after rendering is integrated.",
    }
    reports = project_dir / "reports"
    reports.mkdir(parents=True, exist_ok=True)
    import json
    (reports / "qa-pre-render.json").write_text(
        json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    return report
