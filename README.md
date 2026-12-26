# WHITEBOARD QUIZ VIDEO — PRO EDITION

**Release status: runnable CPU MVP.** This is a working starter renderer and board validator, not yet the complete original agent.

## Working now
- Validate board.json title, question, notes, visual and outro pages.
- Validate image_mode (automatic/upload/mixed), asset manifest paths and upload-only image requirements.
- Render 1280x720 whiteboard slides on CPU using Pillow and encode/mux MP4 with FFmpeg.
- Render Hindi/English text using an available system font (Mukta is included in the downloadable source bundle).
- Basic visual cards for chart, tree, cycle, icons, map placeholder and number; local image page support.
- Basic MP4 QA with ffprobe.

## Not implemented yet
Automatic transcription/word alignment, official answer-key research, real animated geographic maps, handwriting/duster animation, image generation/provider adapters, full thumbnail/SEO/PDF generation, and Windows benchmark matrix.

Important: automatic mode means no upload is required; it does NOT generate images in this MVP. Mixed mode prefers supplied images but does not generate missing assets yet. Maps are placeholders, not geographically accurate maps. Do not treat this as production-complete.

## Requirements
Python 3.10+, Pillow, FFmpeg and ffprobe on PATH.

```bash
python -m pip install -r requirements.txt
mkdir -p demo/voice
cp examples/board.json demo/board.json
python scripts/check_board.py demo
python scripts/render.py demo
python scripts/qa_check.py demo/out/final.mp4
```

Add narration at demo/voice/input.mp3 and set "audio": "voice/input.mp3" in board.json to mux it. Remove audio for a silent preview.

See board.md and visuals.md for the full board conventions.
