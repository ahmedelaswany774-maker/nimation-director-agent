"""Typed data models used by the planning pipeline."""
from __future__ import annotations

from dataclasses import asdict, dataclass, field
from pathlib import Path
from typing import Any
import json


@dataclass
class Shot:
    shot_id: str
    scene_id: str
    narration: str
    duration_seconds: float
    visual_intent: str
    production_method: str = "hybrid"
    camera: str = "medium"
    characters: list[str] = field(default_factory=list)
    status: str = "planned"


@dataclass
class ProjectManifest:
    project_id: str
    title: str
    language: str = "ar"
    aspect_ratio: str = "16:9"
    resolution: str = "1920x1080"
    quality_profile: str = "balanced"
    production_mode: str = "hybrid"
    shots: list[Shot] = field(default_factory=list)
    metadata: dict[str, Any] = field(default_factory=dict)

    def save(self, path: Path) -> None:
        path.write_text(json.dumps(asdict(self), ensure_ascii=False, indent=2), encoding="utf-8")

    @classmethod
    def load(cls, path: Path) -> "ProjectManifest":
        data = json.loads(path.read_text(encoding="utf-8"))
        data["shots"] = [Shot(**item) for item in data.get("shots", [])]
        return cls(**data)
