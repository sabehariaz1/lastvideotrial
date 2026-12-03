# coachingg101 – Equilibrium video (Manim + Kokoro)

## Install (once)
Ubuntu/Debian: `sudo apt install ffmpeg espeak-ng libcairo2-dev libpango1.0-dev pkg-config python3-dev`
macOS: `brew install ffmpeg espeak-ng cairo pango pkg-config`
Windows: install ffmpeg, espeak-ng (MSI), then `pip install manim kokoro soundfile`
Then: `pip install -r requirements.txt`

## Run
1. `python narrate.py`                      # AI voice + timing (first run downloads the model)
2. `manim -qh scene.py CoachingVideo`       # 1080p; use -ql for a fast preview
Output: media/videos/scene/1080p60/CoachingVideo.mp4 (voice and watermark included)

Change voice: VOICE in narrate.py (`af_nicole`, `af_heart`, `bf_emma` w/ `lang_code="b"`).
Handwriting look: set `FONT` in `scene.py` to an installed handwriting font.
