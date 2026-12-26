# Phase 2B — Offline text-to-speech (Mithi Tiny)

Whiteboard Engine uses [Oomni/Mithi Tiny](https://huggingface.co/Oomni/mithi-tiny) for local CPU narration. It supports 11 Indian languages, including Hindi and English, with two voices: Satvik (male) and Charvi (female). The model outputs 24 kHz mono audio and is Apache-2.0 licensed. See the model card for its upstream license and acknowledgements.

## Install (optional)

Keep the base renderer dependency set unchanged:

```bash
python -m pip install -r requirements.txt
python -m pip install -r requirements-tts.txt
```

The first run downloads the model files into `models/mithi-tiny` (about 10 MB of model weights; Python dependencies and runtime storage are additional). It needs internet access once. After the model files and dependencies are installed, synthesis runs locally on CPU; narration text is not sent to a hosted TTS service.

## Generate both voices from a narration file

```bash
python scripts/tts.py --text-file narration.txt --lang hi --voice both --threads 2
```

Outputs: `voice_satvik.wav` and `voice_charvi.wav` in the current directory (or `--out-dir`).

## Generate both voices from board.json

```bash
python scripts/tts.py --board demo --lang hi --voice both --threads 2
```

This extracts visible text from title, question/options/answer label, notes and visual pages in board order. Review the generated narration script before using it: this simple extractor is not a human-written narration and may read option labels or visual labels awkwardly.

## Render with either voice

The existing board schema and default audio behavior remain unchanged. Generate both WAVs, then select one by setting `audio` in `board.json` to a project-relative path, for example:

```json
{
  "audio": "out/voice_satvik.wav"
}
```

Then run the existing validation and render commands:

```bash
python scripts/check_board.py demo
python scripts/render.py demo
python scripts/qa_check.py demo/out/final.mp4
```

To switch to Charvi, change only the audio path to `out/voice_charvi.wav`. Existing projects without an `audio` field still render silently as before. TTS is an optional stage and does not change the renderer or transcription dependencies.

## CPU guidance and limitations

- Default thread count is 2 to avoid saturating modest CPUs; adjust with `--threads`.
- Mithi Tiny is compact but trades some naturalness and expressiveness for size. Proper names, loanwords and numbers can be pronounced imperfectly.
- Long text is synthesized sentence by sentence by the upstream model.
- Model weights are small, but PyTorch and the other Python packages are much larger and may consume significant disk/RAM.
- This is offline inference after one-time model/dependency setup, not a zero-download installation.
