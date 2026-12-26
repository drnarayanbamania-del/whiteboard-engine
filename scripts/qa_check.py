#!/usr/bin/env python3
import argparse,json,subprocess,sys
from pathlib import Path
def probe(p):
 r=subprocess.run(['ffprobe','-v','error','-show_entries','format=duration:stream=codec_type,width,height','-of','json',str(p)],capture_output=True,text=True)
 if r.returncode: raise RuntimeError(r.stderr)
 return json.loads(r.stdout)
def main():
 ap=argparse.ArgumentParser(); ap.add_argument('video'); ap.add_argument('audio',nargs='?'); a=ap.parse_args(); p=Path(a.video)
 if not p.is_file(): print('FAIL: video missing'); return 1
 x=probe(p); streams=x.get('streams',[]); d=float(x.get('format',{}).get('duration',0))
 if d<=0 or not any(z.get('codec_type')=='video' for z in streams): print('FAIL: invalid video stream/duration'); return 1
 if a.audio and Path(a.audio).exists():
  ad=float(probe(a.audio).get('format',{}).get('duration',0))
  if abs(ad-d)>max(1,ad*.02): print(f'WARNING: audio/video duration differs by {abs(ad-d):.2f}s')
 v=next(z for z in streams if z.get('codec_type')=='video')
 print(f'QA_OK: {p} | {d:.2f}s | {v.get("width")}x{v.get("height")}'); return 0
if __name__=='__main__': sys.exit(main())
