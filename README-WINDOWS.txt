Windows launcher build guide

1. Install Python 3.11+ and FFmpeg/ffprobe on PATH.
2. Download WhiteboardQuizVideo-Windows.zip from GitHub Actions artifact.
3. Extract it; keep WhiteboardQuizVideo.exe and scripts folder together.
4. Run the EXE and choose a project folder containing board.json.
5. Use Install core; install transcription/TTS only if required.

The EXE is a one-window launcher, not a fully self-contained engine. Python 3.11+ and FFmpeg are still required. Mithi Tiny downloads model weights on first run. The full advanced animated map/handwriting/SEO/PDF feature set is not implemented yet.
