# Phase 2A — Timestamped transcription

## Install
Keep the base renderer lightweight. Install transcription only when needed:

```bash
python -m pip install -r requirements.txt
python -m pip install -r requirements-transcription.txt
```

The default profile is Whisper **tiny**, CPU, int8, beam size 3. This is deliberately conservative for laptops without an NVIDIA GPU. The first run downloads the model and needs internet access. For better accuracy, try `--model base`; larger models require substantially more RAM and time.

## Transcribe
```bash
python scripts/transcribe.py path/to/recording.mp3 --output-dir work/transcript --model tiny --language hi
```

Use `--language auto` to detect the language, or `--language en` for English. Supported audio/video decoding is delegated to the FFmpeg stack used by faster-whisper.

Outputs:
- `transcript.json`: language, model, source and segment start/end timestamps.
- `transcript.txt`: plain transcript.
- `transcript.srt`: subtitle file.

## Create an editable board draft
```bash
python scripts/transcript_to_board.py work/transcript/transcript.json --output work/board.draft.json --seconds-per-page 12
```

The script groups transcript segments into notes pages and creates a title/outro. It does not infer quiz questions, verify answers, or create visual explanations. The draft is intentionally marked `_draft: true`; review and edit it before copying it to `board.json` and rendering.

## Resource notes
- CPU int8 is the default; CUDA is optional and must be explicitly selected.
- `tiny` is the fastest starting point, not the most accurate model.
- Hindi/English mixed speech may need manual transcript correction.
- The first model download may be large; use a stable connection.
- No cloud API key is required.
