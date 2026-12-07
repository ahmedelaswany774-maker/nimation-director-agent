from pathlib import Path

from animation_director.project import init_project
from animation_director.planner import plan_script
from animation_director.qa import run_qa


def test_pre_render_qa_passes_for_valid_plan(tmp_path: Path):
    project = tmp_path / "episode"
    init_project(project, "QA test")
    script = tmp_path / "script.txt"
    script.write_text("A complete test narration.", encoding="utf-8")
    plan_script(project, script)

    report = run_qa(project)

    assert report["status"] == "PASS"
    assert report["shot_count"] == 1
