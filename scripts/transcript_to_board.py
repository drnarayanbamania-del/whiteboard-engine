#!/usr/bin/env python3
"""Create a non-destructive editable board draft from timestamped transcript JSON."""
import argparse,json,sys
from pathlib import Path

def main():
    ap=argparse.ArgumentParser(description="Convert transcript segments into editable notes pages.")
    ap.add_argument("transcript",help="Path to transcript.json")
    ap.add_argument("--output",default="board.draft.json")
    ap.add_argument("--seconds-per-page",type=float,default=12.0)
    ap.add_argument("--title",default="Whiteboard Lesson")
    args=ap.parse_args()
    src=Path(args.transcript)
    if not src.is_file(): print(f"ERROR: missing transcript: {src}",file=sys.stderr); return 2
    data=json.loads(src.read_text(encoding="utf-8")); segments=data.get("segments",[])
    if not segments: print("ERROR: transcript has no segments",file=sys.stderr); return 2
    pages=[{"type":"title","start":0,"lines":[{"text":args.title,"size":"xl"},{"text":f'Language: {data.get("language","unknown")}','size':'md'}]}]
    bucket=[]; bucket_start=None; limit=max(3,args.seconds_per_page)
    for seg in segments:
        if bucket_start is None: bucket_start=float(seg["start"])
        if bucket and float(seg["start"])-bucket_start>=limit:
            pages.append({"type":"notes","start":round(bucket_start,3),"heading":"Transcript notes","notes":[{"text":x["text"]} for x in bucket]})
            bucket=[]; bucket_start=float(seg["start"])
        bucket.append(seg)
    if bucket:
        pages.append({"type":"notes","start":round(bucket_start,3),"heading":"Transcript notes","notes":[{"text":x["text"]} for x in bucket]})
    last=max(float(segments[-1]["end"]),float(pages[-1]["start"])+2)
    pages.append({"type":"outro","start":round(last,3),"lines":[{"text":"धन्यवाद!","size":"xl"}]})
    board={"fps":30,"image_mode":"automatic","audio":data.get("source"),"transcript":"transcript.json","transcript_language":data.get("language"),"style":{"theme":"white","progress":True},"pages":pages,"_draft":True,"_note":"Auto-generated from transcript. Edit and verify all pages before rendering; this is not a verified quiz/answer key."}
    target=Path(args.output); target.write_text(json.dumps(board,ensure_ascii=False,indent=2),encoding="utf-8")
    print(f'BOARD_DRAFT_OK: {target.resolve()} ({len(pages)} pages); review before use')
    return 0
if __name__=="__main__": sys.exit(main())
