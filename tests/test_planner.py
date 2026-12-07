from pathlib import Path

from animation_director.planner import split_script, plan_script
from animation_director.project import init_project


def test_split_script_prefers_paragraphs():
    assert split_script("Scene one\n\nScene two") == ["Scene one", "Scene two"]


def test_plan_script_writes_storyboard(tmp_path: Path):
    project = tmp_path / "episode"
    init_project(project, "Episode test")
    script = tmp_path / "script.txt"
    script.write_text("المشهد الأول.\n\nالمشهد الثاني.", encoding="utf-8")

    manifest = plan_script(project, script)

    assert len(manifest.shots) == 2
    assert (project / "storyboard" / "shots.json").is_file()
    assert manifest.metadata["estimated_duration_seconds"] > 0
