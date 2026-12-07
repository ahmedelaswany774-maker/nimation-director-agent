"""Build a self-contained synthetic demo video in GitHub Actions."""
from __future__ import annotations

import json
import shutil
import subprocess
from pathlib import Path

from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "demo-output"
WIDTH, HEIGHT, FPS, DURATION = 1280, 720, 25, 12
SPEECH = "أهلاً بيكم. دي عينة اختبار من مشروع المخرج السينمائي. بنجهز المشهد والصوت، وبعدها نطوّر تحريك الشخصية ومزامنة الشفاه."


def require(command: str) -> str:
    found = shutil.which(command)
    if not found:
        raise SystemExit(f"Required program not found: {command}")
    return found


def make_sample_image(path: Path) -> None:
    image = Image.new("RGB", (WIDTH, HEIGHT), "#172b50")
    pixels = image.load()
    for y in range(HEIGHT):
        t = y / HEIGHT
        color = (int(20 + 24 * t), int(42 + 20 * t), int(78 + 28 * t))
        for x in range(WIDTH):
            pixels[x, y] = color
    draw = ImageDraw.Draw(image)
    draw.ellipse((850, -180, 1450, 420), fill="#244b75")
    draw.rounded_rectangle((65, 65, 1215, 655), radius=34, fill="#203b62", outline="#4c83b8", width=4)
    # Simple original cartoon presenter.
    draw.rounded_rectangle((455, 395, 825, 690), radius=110, fill="#10274d")
    draw.ellipse((510, 155, 770, 440), fill="#d99b72")
    draw.ellipse((490, 110, 790, 330), fill="#211b27")
    draw.polygon([(500, 245), (520, 130), (650, 90), (780, 175), (770, 270), (720, 195), (600, 180)], fill="#211b27")
    # Eyes and glasses.
    draw.rounded_rectangle((545, 260, 635, 320), radius=22, outline="#171c2c", width=9)
    draw.rounded_rectangle((650, 260, 740, 320), radius=22, outline="#171c2c", width=9)
    draw.line((635, 288, 650, 288), fill="#171c2c", width=8)
    draw.ellipse((580, 278, 602, 302), fill="#29222a")
    draw.ellipse((683, 278, 705, 302), fill="#29222a")
    draw.arc((600, 325, 690, 385), start=15, end=165, fill="#783d38", width=7)
    draw.rounded_rectangle((565, 470, 715, 525), radius=18, fill="#13b8d4")
    draw.text((590, 486), "DEMO", fill="#09233e")
    draw.text((100, 105), "ANIMATION DIRECTOR", fill="#e8f4ff", stroke_width=1, stroke_fill="#e8f4ff")
    draw.text((100, 155), "Synthetic pipeline preview", fill="#a9d9ff")
    draw.text((100, 585), "IMAGE  +  ARABIC VOICE  +  MP4 EXPORT", fill="#e8f4ff")
    image.save(path)


def run() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    image_path = OUT / "sample_character.png"
    audio_path = OUT / "sample_voice.wav"
    video_path = OUT / "animation_director_demo.mp4"
    make_sample_image(image_path)

    espeak = require("espeak-ng")
    ffmpeg = require("ffmpeg")
    subprocess.run(
        [espeak, "-v", "ar", "-s", "145", "-w", str(audio_path), SPEECH],
        check=True,
    )
    vf = (
        "scale=1280:720:force_original_aspect_ratio=increase,"
        "crop=1280:720,"
        "zoompan=z='min(zoom+0.0007,1.06)':d=300:"
        "x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':"
        "s=1280x720:fps=25,format=yuv420p"
    )
    subprocess.run(
        [
            ffmpeg, "-y", "-loop", "1", "-framerate", str(FPS), "-i", str(image_path),
            "-i", str(audio_path), "-vf", vf, "-af", f"apad=pad_dur={DURATION}",
            "-t", str(DURATION), "-c:v", "libx264", "-preset", "veryfast",
            "-crf", "23", "-c:a", "aac", "-b:a", "128k", "-movflags", "+faststart",
            str(video_path),
        ],
        check=True,
    )
    probe = require("ffprobe")
    result = subprocess.run(
        [probe, "-v", "error", "-show_entries", "stream=codec_type,codec_name,width,height",
         "-of", "json", str(video_path)],
        check=True, capture_output=True, text=True,
    )
    streams = json.loads(result.stdout)["streams"]
    kinds = {stream["codec_type"] for stream in streams}
    if not {"video", "audio"}.issubset(kinds):
        raise SystemExit("QA failed: output must contain both video and audio streams")
    (OUT / "qa-report.json").write_text(
        json.dumps(
            {"status": "PASS", "video": video_path.name, "duration_seconds": DURATION,
             "resolution": "1280x720", "audio_language": "ar",
             "streams": streams, "note": "Camera-motion still-image demo; no character rig or lip-sync yet."},
            ensure_ascii=False, indent=2,
        ),
        encoding="utf-8",
    )
    print(f"Demo created: {video_path}")


if __name__ == "__main__":
    run()
