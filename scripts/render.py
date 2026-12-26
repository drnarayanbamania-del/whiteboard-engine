#!/usr/bin/env python3
import argparse,json,subprocess,sys,tempfile
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
W,H=1280,720
ROOT=Path(__file__).resolve().parents[1]
def probe_duration(path):
 r=subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','default=noprint_wrappers=1:nokey=1',str(path)],capture_output=True,text=True,check=True)
 return float(r.stdout.strip())
def font(size):
 for p in [ROOT/'assets/fonts/mukta-devanagari-400-normal.woff2',Path('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf')]:
  if p.exists():
   try:return ImageFont.truetype(str(p),size)
   except:pass
 return ImageFont.load_default()
def lines(draw,text,f,maxw):
 result=[]; line=''
 for word in str(text).split():
  candidate=(line+' '+word).strip()
  if draw.textbbox((0,0),candidate,font=f)[2]<=maxw:line=candidate
  else:
   if line:result.append(line)
   line=word
 if line:result.append(line)
 return result or ['']
def text_block(d,text,x,y,w,size,color,center=False):
 f=font(size)
 for line in lines(d,text,f,w):
  tw=d.textbbox((0,0),line,font=f)[2]
  d.text((x+(w-tw)//2 if center else x,y),line,font=f,fill=color)
  y+=int(size*1.4)
 return y
def draw_page(p,style,index,total,project):
 theme=style.get('theme','white')
 bg={'green':'#174D3A','black':'#171717','notebook':'#FFFDF5'}.get(theme,'#FAFAF7')
 fg='#F7F7F7' if theme in ('green','black') else '#202124'; red='#E34A42'
 im=Image.new('RGB',(W,H),bg); d=ImageDraw.Draw(im)
 exam=' • '.join(v for v in (style.get('exam',''),style.get('subject','')) if v)
 if exam:d.text((W-40,24),exam,font=font(19),fill='#8B929B',anchor='ra')
 typ=p.get('type'); y=105
 if typ in ('title','outro'):
  for item in p.get('lines',[{'text':p.get('heading','Whiteboard Quiz Video'),'size':'xl'}]):
   y=text_block(d,item.get('text',''),80,y,W-160,{'xl':58,'lg':46,'md':34,'sm':26}.get(item.get('size','md'),34),fg,True)+24
 elif typ=='question':
  d.rounded_rectangle((55,35,350,91),radius=15,outline=red,width=3)
  d.text((75,47),f"प्रश्न {p.get('number','')} / {p.get('total','')}",font=font(27),fill=fg)
  y=text_block(d,p.get('question',{}).get('text',''),80,135,W-160,37,fg)+25
  for j,opt in enumerate(p.get('options',[])[:4]):
   yy=y+j*82; d.rounded_rectangle((85,yy,1195,yy+64),radius=12,outline='#9299A2',width=2)
   d.ellipse((102,yy+10,146,yy+54),outline=red,width=2)
   d.text((124,yy+32),str(opt.get('label',chr(65+j))),font=font(21),fill=fg,anchor='mm')
   text_block(d,opt.get('text',''),170,yy+9,990,25,fg)
  if p.get('answer'):d.text((W//2,H-70),'उत्तर: '+str(p['answer'].get('label','')),font=font(34),fill='#35A66A',anchor='mm')
 elif typ=='notes':
  text_block(d,p.get('heading','व्याख्या'),60,50,W-120,40,red,True); y=145
  for note in p.get('notes',[]):
   txt=note.get('text') or ' → '.join(note.get('steps',[]))
   y=text_block(d,'• '+txt,90,y,W-180,29,fg)+25
 elif typ=='visual':
  v=p.get('visual',{}); kind=v.get('kind','visual')
  text_block(d,p.get('heading',f'Visual — {kind}'),60,45,W-120,40,red,True)
  d.rounded_rectangle((100,130,1180,630),radius=22,outline='#9299A2',width=3)
  if kind=='image' and v.get('src'):
   try:
    pic=Image.open(project/v['src']).convert('RGB'); pic.thumbnail((980,440)); im.paste(pic,((W-pic.width)//2,170))
   except Exception:text_block(d,'Image file could not be decoded',160,340,960,30,fg,True)
  elif kind=='number':
   d.text((W//2,310),str(v.get('value','?')),font=font(110),fill=red,anchor='mm')
   text_block(d,v.get('text',''),150,430,980,32,fg,True)
  else:
   if kind=='chart': labels=[f"{x.get('label','')}: {x.get('value','')}" for x in v.get('items',[])]
   elif kind=='icons':labels=[x.get('text','') for x in v.get('items',[])]
   elif kind=='cycle':labels=[x.get('text','') for x in v.get('steps',[])]
   elif kind=='tree':labels=[v.get('root','')]+[x.get('text','') for x in v.get('children',[])]
   elif kind=='map':labels=['Map placeholder — geographic renderer not included']
   else:labels=[kind]
   for j,label in enumerate(labels[:8]):
    yy=165+j*53;d.rounded_rectangle((180,yy,1100,yy+43),radius=9,outline=red,width=2)
    text_block(d,label,195,yy+5,890,23,fg,True)
 if style.get('progress',True):
  d.line((65,H-25,W-65,H-25),fill='#888888',width=3)
  d.line((65,H-25,65+(W-130)*(index+1)/max(total,1),H-25),fill=red,width=5)
 return im
def main():
 ap=argparse.ArgumentParser(); ap.add_argument('project'); ap.add_argument('--output',default='out/final.mp4'); a=ap.parse_args()
 root=Path(a.project).resolve(); b=json.loads((root/'board.json').read_text(encoding='utf-8'))
 pages=b['pages']; fps=int(b.get('fps',30)); audio=root/b['audio'] if b.get('audio') else None
 duration=probe_duration(audio) if audio and audio.exists() else max(float(p['start']) for p in pages)+5
 out=root/a.output; out.parent.mkdir(parents=True,exist_ok=True)
 with tempfile.TemporaryDirectory() as tmp:
  tmp=Path(tmp); concat=tmp/'concat.txt'
  with concat.open('w',encoding='utf-8') as f:
   for i,p in enumerate(pages):
    end=float(pages[i+1]['start']) if i+1<len(pages) else duration
    seconds=max(.05,min(end,duration)-float(p['start']))
    frame=tmp/f'{i:04}.png'; draw_page(p,b.get('style',{}),i,len(pages),root).save(frame)
    f.write(f"file '{frame.as_posix()}'\nduration {seconds:.4f}\n")
   f.write(f"file '{(tmp/f'{len(pages)-1:04}.png').as_posix()}'\n")
  cmd=['ffmpeg','-y','-hide_banner','-loglevel','error','-safe','0','-f','concat','-i',str(concat),'-r',str(fps)]
  if audio and audio.exists():cmd+=['-i',str(audio),'-map','0:v:0','-map','1:a:0','-c:a','aac','-b:a','192k','-shortest']
  else:cmd+=['-an']
  cmd+=['-t',f'{duration:.4f}','-c:v','libx264','-pix_fmt','yuv420p','-movflags','+faststart',str(out)]
  subprocess.run(cmd,check=True)
 print(f'RENDER_OK: {out} ({duration:.2f}s, {fps}fps)')
if __name__=='__main__':
 try:main()
 except FileNotFoundError as e:print('Missing tool/file:',e,file=sys.stderr);sys.exit(2)
 except subprocess.CalledProcessError as e:print('FFmpeg failed:',e,file=sys.stderr);sys.exit(1)
