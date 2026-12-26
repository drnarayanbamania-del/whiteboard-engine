#!/usr/bin/env python3
"""Offline local TTS for Whiteboard Quiz Video using Oomni/Mithi Tiny."""
import argparse
import importlib.util
import json
import sys
from pathlib import Path

MODEL_ID = "Oomni/mithi-tiny"
VOICES = ("satvik", "charvi")
LANGUAGES = ("hi", "en", "bn", "gu", "kn", "ml", "mr", "or", "pa", "ta", "te")


def board_text(project):
    board_path = Path(project).resolve() / "board.json"
    board = json.loads(board_path.read_text(encoding="utf-8"))
    chunks = []
    for page in board.get("pages", []):
        kind = page.get("type")
        if kind in ("title", "outro"):
            chunks.extend(x.get("text", "") for x in page.get("lines", []))
        elif kind == "question":
            chunks.append(page.get("question", {}).get("text", ""))
            chunks.extend(x.get("text", "") for x in page.get("options", []))
            if page.get("answer"):
                chunks.append("उत्तर। " + str(page["answer"].get("label", "")))
        elif kind == "notes":
            chunks.append(page.get("heading", ""))
            for note in page.get("notes", []):
                chunks.append(note.get("text") or "। ".join(note.get("steps", [])))
        elif kind == "visual":
            chunks.append(page.get("heading", ""))
            visual = page.get("visual", {})
            chunks.append(visual.get("text", ""))
            chunks.extend(str(x.get("label", x.get("text", ""))) for x in visual.get("items", []))
            chunks.extend(str(x.get("text", "")) for x in visual.get("steps", []))
            chunks.extend(str(x.get("text", "")) for x in visual.get("children", []))
    return "\n".join(x.strip() for x in chunks if isinstance(x, str) and x.strip())


def resolve_model_dir(model_dir):
    path = Path(model_dir).expanduser().resolve()
    if (path / "run.py").is_file():
        return path
    try:
        from huggingface_hub import snapshot_download
    except ImportError as exc:
        raise RuntimeError("Install optional TTS dependencies first: pip install -r requirements-tts.txt") from exc
    path.mkdir(parents=True, exist_ok=True)
    snapshot_download(repo_id=MODEL_ID, local_dir=str(path))
    if not (path / "run.py").is_file():
        raise RuntimeError(f"Model download did not contain run.py: {path}")
    return path


def load_model(model_dir, threads):
    import torch
    torch.set_num_threads(max(1, int(threads)))
    module_path = Path(model_dir) / "run.py"
    spec = importlib.util.spec_from_file_location("mithi_tiny_runtime", module_path)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"Cannot load Mithi Tiny runtime: {module_path}")
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module.Mithi(device="cpu")


def main(argv=None):
    ap = argparse.ArgumentParser(description="Generate local/offline Mithi Tiny narration WAV files.")
    source = ap.add_mutually_exclusive_group(required=True)
    source.add_argument("--text-file", help="UTF-8 narration text file")
    source.add_argument("--board", help="Project directory containing board.json; extracts visible page text")
    ap.add_argument("--lang", choices=LANGUAGES, default="hi")
    ap.add_argument("--voice", choices=("satvik", "charvi", "both"), default="both")
    ap.add_argument("--model-dir", default="models/mithi-tiny", help="Local model folder; downloaded here on first run")
    ap.add_argument("--out-dir", help="Output folder (default: PROJECT/out or current directory)")
    ap.add_argument("--threads", type=int, default=2, help="CPU threads; default 2 for modest laptops")
    args = ap.parse_args(argv)

    text = board_text(args.board) if args.board else Path(args.text_file).read_text(encoding="utf-8")
    if not text.strip():
        ap.error("No narration text found.")
    project = Path(args.board).resolve() if args.board else None
    out_dir = Path(args.out_dir).resolve() if args.out_dir else (project / "out" if project else Path.cwd())
    out_dir.mkdir(parents=True, exist_ok=True)

    model_dir = resolve_model_dir(args.model_dir)
    tts = load_model(model_dir, args.threads)
    voices = VOICES if args.voice == "both" else (args.voice,)
    for voice in voices:
        audio = tts.synthesize(text, lang=args.lang, voice=voice)
        output = out_dir / f"voice_{voice}.wav"
        tts.save(audio, str(output))
        print(f"TTS_OK: {output} (voice={voice}, sample_rate=24000)")
    print("TTS_DONE: local CPU inference; no text is sent to a cloud TTS service.")


if __name__ == "__main__":
    try:
        main()
    except Exception as exc:
        print(f"TTS_ERROR: {exc}", file=sys.stderr)
        sys.exit(1)
