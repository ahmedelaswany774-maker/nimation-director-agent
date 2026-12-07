"""Deterministic first-pass script-to-shot planning."""
from __future__ import annotations

from pathlib import Path
import re

from .models import ProjectManifest, Shot


def split_script(text: str) -> list[str]:
    # Prefer blank-line scene/paragraph boundaries; fall back to sentence chunks.
    blocks = [part.strip() for part in re.split(r"\n\s*\n", text) if part.strip()]
    if len(blocks) > 1:
        return blocks
    sentences = re.split(r"(?<=[.!?؟])\s+", text.strip())
    return [part.strip() for part in sentences if part.strip()]


def plan_script(project_dir: Path, script_path: Path) -> ProjectManifest:
    project_dir = project_dir.expanduser().resolve()
    script_path = script_path.expanduser().resolve()
    manifest_path = project_dir / "project.json"
    if not manifest_path.exists():
        raise FileNotFoundError(f"Project manifest not found: {manifest_path}")
    if not script_path.is_file():
        raise FileNotFoundError(f"Script file not found: {script_path}")

    manifest = ProjectManifest.load(manifest_path)
    raw = script_path.read_text(encoding="utf-8-sig").strip()
    if not raw:
        raise ValueError("The script is empty.")

    blocks = split_script(raw)
    shots: list[Shot] = []
    for index, block in enumerate(blocks, start=1):
        # Arabic narration is commonly slower; 125 wpm is a conservative planning estimate.
        words = len(block.split())
        duration = max(4.0, round(words / 2.1, 1))
        shots.append(Shot(
            shot_id=f"SHOT-{index:03d}",
            scene_id=f"SCENE-{index:03d}",
            narration=block,
            duration_seconds=duration,
            visual_intent="Illustrate the narration with a clear subject, readable action, and coherent setting.",
            production_method="hybrid",
            camera="medium",
        ))

    manifest.shots = shots
    manifest.metadata["source_script"] = script_path.name
    manifest.metadata["estimated_duration_seconds"] = round(sum(s.duration_seconds for s in shots), 1)
    manifest.save(manifest_path)
    (project_dir / "script" / "source.txt").write_text(raw, encoding="utf-8")
    import json
    (project_dir / "storyboard" / "shots.json").write_text(
        json.dumps([shot.__dict__ for shot in shots], ensure_ascii=False, indent=2),
        encoding="utf-8",
    )
    return manifest
