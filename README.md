# WHITEBOARD QUIZ VIDEO — PRO EDITION

**Release status: CPU rendering MVP + Phase 2A transcription handoff + Phase 2B offline TTS.** Not yet the complete original agent.

## Working now
- Validate board.json title, question, notes, visual and outro pages.
- Validate image_mode (automatic/upload/mixed), asset manifest paths and upload-only image requirements.
- Render 1280x720 whiteboard slides on CPU using Pillow and encode/mux MP4 with FFmpeg.
- Render Hindi/English text using an available system font (Mukta is included in the downloadable source bundle).
- Basic visual cards for chart, tree, cycle, icons, map placeholder and number; local image page support.
- Basic MP4 QA with ffprobe.
- Optional faster-whisper transcription to timestamped JSON, TXT and SRT.
- Generate an editable notes-page board draft from transcript segments.
- Optional offline CPU text-to-speech with Mithi Tiny (Satvik male + Charvi female).

## Phase 2A — transcription
The base renderer remains lightweight. Install the optional transcription dependency and run:

```bash
python -m pip install -r requirements.txt
python -m pip install -r requirements-transcription.txt
python scripts/transcribe.py recording.mp3 --output-dir work/transcript --model tiny --language hi
python scripts/transcript_to_board.py work/transcript/transcript.json --output work/board.draft.json
```

## Phase 2B — offline TTS
Install optional dependencies and synthesize both voices:

```bash
python -m pip install -r requirements-tts.txt
python scripts/tts.py --board demo --lang hi --voice both --threads 2
```

This creates `demo/out/voice_satvik.wav` and `demo/out/voice_charvi.wav`. Set `"audio": "out/voice_satvik.wav"` (or Charvi) in that project's board.json, then use the normal validation and render flow. The first run downloads Mithi Tiny once; after setup, synthesis runs locally on CPU. See [docs/TTS_OFFLINE.md](docs/TTS_OFFLINE.md).

## Limitations
TTS unit tests are included but have not yet been executed in this environment. Model inference also has not been run here; Mithi Tiny weights and the optional Python stack must be installed separately. The model weights are small, but PyTorch and its dependencies require substantially more disk/RAM. Tiny is a CPU-friendly starting point, not a guarantee of perfect Hindi/English pronunciation.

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

See board.md, docs/TRANSCRIPTION_PIPELINE.md and docs/TTS_OFFLINE.md for details.
