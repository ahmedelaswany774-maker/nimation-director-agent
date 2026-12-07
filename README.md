# Animation Director Agent

A hybrid 3D + AI animation-production agent. The first milestone establishes a reliable, provider-agnostic production core: project intake, script breakdown, storyboard manifest, asset registry, render planning, and quality checks.

## Design targets
- Production mode: Hybrid (reusable 3D characters/scenes + AI-generated shots where appropriate)
- Quality/cost profile: Balanced
- Output target: configurable; default 1080p landscape, with 720p preview support
- Core tools: Python, Blender (optional runtime), FFmpeg (optional runtime)
- No model/provider credentials are stored in the repository.

## Current milestone
This repository starts with a runnable planning pipeline. It does not claim to generate finished animation yet. Rendering adapters are explicit interfaces and report missing runtime dependencies instead of silently pretending a render succeeded.

## Quick start
```bash
python -m venv .venv
# Windows: .venv\\Scripts\\activate
# Linux/macOS: source .venv/bin/activate
pip install -e .
anim-director init ./my-project --title "Episode 001"
anim-director plan ./my-project --script ./script.txt
anim-director qa ./my-project
```

## Project layout
A generated project contains `project.json`, `script/`, `storyboard/`, `assets/`, `scenes/`, `renders/`, `final/`, and `reports/`.

## Safety and privacy
Keep API keys, access tokens, private photos, voice recordings, and unreleased media out of Git. Store them in local environment variables or private asset storage. This repository is public; only commit code and synthetic examples.

## Roadmap
1. Production core: intake, script segmentation, storyboard, manifests, deterministic QA.
2. Hybrid rendering: Blender scene adapter and swappable AI image/video providers.
3. Character continuity: character bible, reusable rigs/assets, lip-sync and facial animation.
4. Autonomous production: shot retries, render budgeting, final export and analytics.
