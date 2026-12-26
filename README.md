# WHITEBOARD QUIZ VIDEO — PRO EDITION

**Release status: CPU rendering MVP + Phase 2A timestamped transcription handoff.** Not yet the complete original agent.

## Working now
- Validate board.json title, question, notes, visual and outro pages.
- Validate image_mode (automatic/upload/mixed), asset manifest paths and upload-only image requirements.
- Render 1280x720 whiteboard slides on CPU using Pillow and encode/mux MP4 with FFmpeg.
- Render Hindi/English text using an available system font (Mukta is included in the downloadable source bundle).
- Basic visual cards for chart, tree, cycle, icons, map placeholder and number; local image page support.
- Basic MP4 QA with ffprobe.
- Optional faster-whisper transcription to timestamped JSON, TXT and SRT.
- Generate an editable notes-page board draft from transcript segments.

## Phase 2A — transcription
The base renderer remains lightweight. Install the optional transcription dependency and run:

```bash
python -m pip install -r requirements.txt
python -m pip install -r requirements-transcription.txt
python scripts/transcribe.py recording.mp3 --output-dir work/transcript --model tiny --language hi
python scripts/transcript_to_board.py work/transcript/transcript.json --output work/board.draft.json
```

Review the draft, copy it into a project as board.json, add the audio file under that project, and set its project-relative path in board.json before rendering. See docs/TRANSCRIPTION_PIPELINE.md.

## Limitations
Transcription has not yet been verified against a real recording in this environment. First run downloads a Whisper model. Tiny is a CPU-friendly starting point, not a guarantee of perfect Hindi/English transcription.

Automatic mode does not generate images. Mixed mode does not generate missing assets. Maps are placeholders, not geographically accurate maps. There is no official answer-key research, quiz-answer verification, real animated map renderer, handwriting/duster animation, AI image provider adapter, thumbnail/SEO/PDF generation yet. Do not treat this as production-complete.

## Renderer setup
Python 3.10+, Pillow, FFmpeg and ffprobe on PATH.

```bash
python -m pip install -r requirements.txt
mkdir -p demo
cp examples/board.json demo/board.json
python scripts/check_board.py demo
python scripts/render.py demo
python scripts/qa_check.py demo/out/final.mp4
```

See board.md and docs/TRANSCRIPTION_PIPELINE.md for details.
