# WHITEBOARD QUIZ VIDEO — PRO EDITION

The repository contains the CPU rendering MVP, timestamped transcription handoff, optional offline Mithi Tiny TTS, and a Windows desktop launcher.

## Windows desktop launcher
A single-window Tkinter GUI is provided in `app.py`. It offers buttons for dependency installation, transcription, editable board-draft creation, board validation, both Mithi Tiny voices, MP4 rendering and basic QA.

### Build a Windows EXE
The GitHub Actions workflow `.github/workflows/build-windows.yml` builds a one-file Windows GUI executable and packages it with the Python engine scripts. Open the repository's **Actions** tab, select **Build Windows desktop launcher**, and download the `WhiteboardQuizVideo-Windows` artifact after a successful run. The workflow also runs on relevant pushes.

**Important runtime requirements:** this is a desktop launcher, not a fully self-contained engine. The target Windows PC needs Python 3.11+ (the GUI invokes the Python launcher for engine scripts) and FFmpeg/ffprobe on PATH. The app asks before installing optional transcription/TTS dependencies. The Mithi Tiny model downloads once; subsequent synthesis is local CPU. The ZIP includes the launcher and scripts folder; keep them together.

## Current engine capabilities
- Validate existing MVP `board.json` pages and assets.
- Render slide-based 1280×720 whiteboard MP4 using Pillow + FFmpeg.
- Optional faster-whisper transcription to JSON/TXT/SRT.
- Editable notes-page board draft from timestamped transcript.
- Optional offline CPU TTS with Mithi Tiny (Satvik male + Charvi female).

## Not production-complete yet
The original supplied skill brief describes substantially more than this repository currently implements. Advanced animated India/state maps and geographic data, pen/handwriting/duster animation, speech-timed item drawing, image generation and image callouts, official answer-key research, complete SEO/chapter pack, thumbnail generation and designed PDF notes are not yet implemented. The current renderer is a slide-based MVP with a map placeholder. Do not treat this as a finished one-click voice-to-video product.

See `PRO_RUNTIME_STATUS.md`, `docs/TRANSCRIPTION_PIPELINE.md` and `docs/TTS_OFFLINE.md`.
