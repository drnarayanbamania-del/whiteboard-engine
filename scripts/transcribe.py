#!/usr/bin/env python3
"""CPU-friendly Whisper transcription. Requires optional faster-whisper dependency."""
import argparse, json, sys
from pathlib import Path

def stamp(seconds):
    ms=max(0,round(float(seconds)*1000))
    h,ms=divmod(ms,3600000); m,ms=divmod(ms,60000); s,ms=divmod(ms,1000)
    return f"{h:02}:{m:02}:{s:02},{ms:03}"

def main():
    ap=argparse.ArgumentParser(description="Transcribe audio and export timestamped JSON, TXT and SRT.")
    ap.add_argument("audio", help="Input audio/video file supported by FFmpeg")
    ap.add_argument("--output-dir", default="transcript", help="Output directory")
    ap.add_argument("--model", default="tiny", choices=["tiny","base","small","medium","large-v3"])
    ap.add_argument("--language", default="auto", help="Language code such as hi or en; auto detects")
    ap.add_argument("--device", default="cpu", choices=["cpu","cuda"])
    ap.add_argument("--compute-type", default="int8", help="CPU default int8; use float16 for supported CUDA")
    ap.add_argument("--beam-size", type=int, default=3)
    ap.add_argument("--vad", action="store_true", help="Enable voice activity filtering")
    args=ap.parse_args()
    source=Path(args.audio).expanduser().resolve()
    if not source.is_file():
        print(f"ERROR: audio file not found: {source}",file=sys.stderr); return 2
    try:
        from faster_whisper import WhisperModel
    except ImportError:
        print("ERROR: faster-whisper is not installed. Run: python -m pip install -r requirements-transcription.txt",file=sys.stderr); return 3
    out=Path(args.output_dir); out.mkdir(parents=True,exist_ok=True)
    print(f"Loading Whisper {args.model} on {args.device}/{args.compute_type}...")
    model=WhisperModel(args.model,device=args.device,compute_type=args.compute_type)
    lang=None if args.language.lower()=="auto" else args.language
    segments,info=model.transcribe(str(source),language=lang,beam_size=max(1,args.beam_size),vad_filter=args.vad)
    rows=[]
    for seg in segments:
        rows.append({"id":len(rows)+1,"start":round(float(seg.start),3),"end":round(float(seg.end),3),"text":seg.text.strip()})
    if not rows:
        print("ERROR: no speech segments detected",file=sys.stderr); return 4
    payload={"source":str(source),"model":args.model,"language":info.language,"language_probability":round(float(info.language_probability),4),"duration":round(float(info.duration),3),"segments":rows}
    (out/"transcript.json").write_text(json.dumps(payload,ensure_ascii=False,indent=2),encoding="utf-8")
    (out/"transcript.txt").write_text("\n".join(x["text"] for x in rows)+"\n",encoding="utf-8")
    with (out/"transcript.srt").open("w",encoding="utf-8") as f:
        for row in rows:
            f.write(f'{row["id"]}\n{stamp(row["start"])} --> {stamp(row["end"])}\n{row["text"]}\n\n')
    print(f'TRANSCRIBE_OK: {len(rows)} segments; language={info.language}; outputs={out.resolve()}')
    return 0

if __name__=="__main__":
    try: sys.exit(main())
    except KeyboardInterrupt: print("Cancelled",file=sys.stderr); sys.exit(130)
