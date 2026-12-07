"""Project creation and filesystem conventions."""
from __future__ import annotations

from pathlib import Path
import re
import uuid

from .models import ProjectManifest

PROJECT_DIRS = (
    "script", "characters", "assets", "storyboard", "scenes",
    "renders", "compositing", "final", "reports",
)


def slugify(value: str) -> str:
    value = re.sub(r"[^a-zA-Z0-9_-]+", "-", value.strip().lower())
    return value.strip("-") or "animation-project"


def init_project(path: Path, title: str) -> ProjectManifest:
    path = path.expanduser().resolve()
    path.mkdir(parents=True, exist_ok=True)
    for name in PROJECT_DIRS:
        (path / name).mkdir(exist_ok=True)
    manifest = ProjectManifest(project_id=str(uuid.uuid4()), title=title)
    manifest.save(path / "project.json")
    (path / "README.md").write_text(
        f"# {title}\n\nAnimation Director project workspace.\n",
        encoding="utf-8",
    )
    return manifest
