# Architecture

## Production strategy

The agent uses a hybrid shot-level router. Reusable characters, dialogue coverage, and repeatable blocking belong in the 3D pipeline. AI-generated imagery/video is reserved for shots where it adds value (establishing shots, stylized environments, or difficult one-off visuals). A compositor assembles approved shot outputs.

## Components

- **Intake**: validates script, audio, visual references, language, aspect ratio, and delivery target.
- **Script planner**: segments narration into scenes/shots and estimates timing.
- **Storyboard director**: assigns shot intent, framing, camera movement, and continuity constraints.
- **Asset registry**: tracks reusable character, prop, environment, and audio assets by stable IDs.
- **Shot router**: selects Blender, AI provider, or a mixed workflow per shot.
- **Render adapters**: provider-specific implementations behind stable interfaces.
- **QA supervisor**: validates manifests before rendering and media/continuity after rendering.
- **Delivery**: assembles approved shots, exports final media, and archives reports.

## Non-negotiable engineering rules

1. Never report a render as complete unless an output file exists and passes media validation.
2. Keep providers swappable; no production logic should depend on one AI vendor.
3. Store credentials outside Git and keep private media outside the public repository.
4. Make every shot independently retryable.
5. Preserve character identity through reusable asset references, not repeated text prompts alone.
6. Separate pre-render checks from post-render visual/audio QA.

## Current implementation boundary

Version 0.1 implements project creation, script segmentation, storyboard JSON generation, and pre-render structural QA. Blender, AI generation, lip-sync, compositing, and final media QA are planned adapters and are not yet implemented.
