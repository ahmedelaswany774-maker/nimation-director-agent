# Animation Director Agent

A hybrid 3D + AI animation-production agent. The repository currently contains a runnable planning core and a GitHub Actions synthetic demo pipeline.

## Current capabilities
- Initialize a production project and organize its folders.
- Break a script into storyboard shots and run pre-render structural QA.
- Run a synthetic end-to-end media smoke test in GitHub Actions: generate an original cartoon-style placeholder frame, synthesize Arabic speech with eSpeak NG, assemble an H.264/AAC MP4 with FFmpeg, and verify that both audio and video streams exist.
- Download the generated MP4, image, audio, and QA report from the workflow artifact.

## Run the demo
1. Open the **Actions** tab in this repository.
2. Select **demo-sample**.
3. Click **Run workflow** on the `main` branch.
4. Open the completed run and download the `animation-director-demo` artifact.

A push changing `scripts/create_demo.py`, this workflow, or this README also starts the demo automatically.

## Important limitation
This is a pipeline smoke test, not the final animation engine: the character is a generated placeholder illustration with a slow camera zoom. Arabic speech is synthetic. It does not yet include a reusable 3D rig, true body/face animation, or lip synchronization. Those remain the next production milestones.

## Design targets
- Production mode: Hybrid (reusable 3D characters/scenes + AI-generated shots where appropriate)
- Quality/cost profile: Balanced
- Output target: 720p preview; configurable final output
- Core tools: Python, Blender (optional runtime), FFmpeg
- No provider credentials are stored in the repository.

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

## Safety and privacy
Keep API keys, access tokens, private photos, voice recordings, and unreleased media out of Git. This repository is public; only commit code and synthetic examples.
