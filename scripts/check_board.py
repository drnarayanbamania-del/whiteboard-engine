#!/usr/bin/env python3
import json,sys
from pathlib import Path
VALID={'title','question','notes','visual','outro'}
def main():
 if len(sys.argv)<2: print('Usage: python scripts/check_board.py PROJECT'); return 2
 root=Path(sys.argv[1]).resolve(); f=root/'board.json'
 if not f.is_file(): print('ERROR: board.json missing'); return 2
 try: b=json.loads(f.read_text(encoding='utf-8'))
 except Exception as e: print('ERROR: invalid JSON:',e); return 2
 errors=[]; warnings=[]; mode=b.get('image_mode','automatic')
 if mode not in ('automatic','upload','mixed'): errors.append('image_mode must be automatic, upload, or mixed')
 pages=b.get('pages')
 if not isinstance(pages,list) or not pages: errors.append('pages must be a non-empty array'); pages=[]
 starts=[]
 for i,p in enumerate(pages):
  if not isinstance(p,dict): errors.append(f'page {i+1} must be object'); continue
  if p.get('type') not in VALID: errors.append(f'page {i+1}: unsupported type')
  s=p.get('start')
  if not isinstance(s,(int,float)) or s<0: errors.append(f'page {i+1}: invalid start')
  else: starts.append(s)
  if p.get('type')=='question' and not p.get('question',{}).get('text'): errors.append(f'page {i+1}: question.text required')
  if p.get('type')=='visual':
   v=p.get('visual',{})
   if v.get('kind') not in ('map','image','chart','tree','cycle','icons','number'): errors.append(f'page {i+1}: unsupported visual kind')
   if v.get('kind')=='image':
    src=v.get('src')
    if src:
     fp=(root/src).resolve()
     if root not in fp.parents or not fp.is_file(): errors.append(f'page {i+1}: image missing/outside project: {src}')
    elif mode=='upload': errors.append(f'page {i+1}: upload mode requires image src')
    else: warnings.append(f'page {i+1}: no image src; placeholder will render')
 if starts!=sorted(starts): errors.append('pages must be in ascending start order')
 for a in b.get('image_assets',[]):
  p=a.get('path',''); fp=(root/p).resolve()
  if not p or root not in fp.parents or not fp.is_file(): errors.append(f'asset {a.get("id")}: invalid or missing path {p}')
 if b.get('audio'):
  fp=(root/b['audio']).resolve()
  if root not in fp.parents or not fp.is_file(): errors.append('audio file missing or outside project: '+b['audio'])
 for x in warnings: print('WARNING:',x)
 for x in errors: print('ERROR:',x)
 if errors: print(f'FAIL: {len(errors)} error(s)'); return 1
 print(f'OK: {len(pages)} page(s), image_mode={mode}'); return 0
if __name__=='__main__': sys.exit(main())
