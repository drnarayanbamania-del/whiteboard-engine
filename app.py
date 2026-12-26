#!/usr/bin/env python3
"""Whiteboard Quiz Video PRO — Windows desktop launcher for the current engine MVP."""
import os, sys, subprocess, threading, queue
from pathlib import Path
import tkinter as tk
from tkinter import ttk, filedialog, messagebox

ROOT = Path(getattr(sys, "_MEIPASS", Path(__file__).resolve().parent))
SCRIPTS = ROOT / "scripts"
LOGS = queue.Queue()

class Desktop(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Whiteboard Quiz Video PRO")
        self.geometry("900x680")
        self.minsize(760, 580)
        self.project=tk.StringVar()
        self.audio=tk.StringVar()
        self.lang=tk.StringVar(value="hi")
        self.whisper=tk.StringVar(value="tiny")
        self.voice=tk.StringVar(value="both")
        self.status=tk.StringVar(value="Ready — project folder select karein.")
        self._ui()
        self.after(120,self._drain)

    def _ui(self):
        s=ttk.Style(self)
        try:s.theme_use("vista")
        except tk.TclError:pass
        root=ttk.Frame(self,padding=18);root.pack(fill="both",expand=True)
        ttk.Label(root,text="WHITEBOARD QUIZ VIDEO",font=("Segoe UI",21,"bold")).pack(anchor="w")
        ttk.Label(root,text="PRO Desktop • Hindi / English • Local CPU workflow").pack(anchor="w",pady=(0,14))
        p=ttk.LabelFrame(root,text="Project folder (contains board.json)",padding=10);p.pack(fill="x")
        row=ttk.Frame(p);row.pack(fill="x")
        ttk.Entry(row,textvariable=self.project).pack(side="left",fill="x",expand=True)
        ttk.Button(row,text="Browse…",command=self.pick_project).pack(side="left",padx=6)
        a=ttk.LabelFrame(root,text="Recording (for transcription)",padding=10);a.pack(fill="x",pady=8)
        row=ttk.Frame(a);row.pack(fill="x")
        ttk.Entry(row,textvariable=self.audio).pack(side="left",fill="x",expand=True)
        ttk.Button(row,text="Choose audio…",command=self.pick_audio).pack(side="left",padx=6)
        opts=ttk.Frame(root);opts.pack(fill="x")
        for title,var,vals in [("Language",self.lang,["hi","en","auto","bn","gu","kn","ml","mr","or","pa","ta","te"]),("Whisper",self.whisper,["tiny","base","small","medium","large-v3"]),("TTS voices",self.voice,["both","satvik","charvi"])]:
            f=ttk.LabelFrame(opts,text=title,padding=8);f.pack(side="left",fill="x",expand=True,padx=4)
            ttk.Combobox(f,textvariable=var,values=vals,state="readonly").pack(fill="x")
        g=ttk.LabelFrame(root,text="Workflow",padding=10);g.pack(fill="x",pady=9)
        actions=[("Install core",self.install_core),("Install transcription",self.install_transcription),("Install TTS",self.install_tts),("Transcribe audio",self.transcribe),("Create board draft",self.draft),("Validate board",self.validate),("Generate voice WAVs",self.tts),("Render MP4",self.render),("Check MP4",self.qa)]
        for i,(label,fn) in enumerate(actions):
            ttk.Button(g,text=label,command=fn).grid(row=i//3,column=i%3,sticky="ew",padx=4,pady=4,ipady=5)
        for c in range(3):g.columnconfigure(c,weight=1)
        lf=ttk.LabelFrame(root,text="Activity log",padding=8);lf.pack(fill="both",expand=True)
        self.log=tk.Text(lf,height=12,wrap="word",state="disabled",font=("Consolas",9))
        sb=ttk.Scrollbar(lf,command=self.log.yview);self.log.configure(yscrollcommand=sb.set)
        self.log.pack(side="left",fill="both",expand=True);sb.pack(side="right",fill="y")
        ttk.Label(root,textvariable=self.status,relief="sunken",anchor="w").pack(fill="x",pady=(8,0))
        ttk.Label(root,text="Current MVP: slide-based renderer. Advanced animated maps, handwriting, verified answers, thumbnail/SEO/PDF are not yet complete.",foreground="#9a4b00",wraplength=850).pack(anchor="w",pady=(6,0))

    def pick_project(self):
        p=filedialog.askdirectory(title="Select folder containing board.json")
        if p:self.project.set(p)
    def pick_audio(self):
        p=filedialog.askopenfilename(filetypes=[("Audio/video","*.mp3 *.wav *.m4a *.aac *.ogg *.opus *.mp4 *.mkv"),("All files","*.*")])
        if p:self.audio.set(p)
    def project_dir(self):
        p=Path(self.project.get()).expanduser()
        if not p.is_dir():messagebox.showerror("Project required","Valid project folder select karein.");return None
        return p
    def py(self):
        return ["py","-3"] if getattr(sys,"frozen",False) else [sys.executable]
    def script(self,name):
        p=SCRIPTS/name
        if not p.is_file():messagebox.showerror("Engine file missing",f"Missing {p}.");return None
        return p
    def run(self,args,cwd=None):
        def job():
            self.status.set("Working…")
            LOGS.put("$ "+" ".join(map(str,args)))
            try:
                proc=subprocess.Popen(args,cwd=str(cwd) if cwd else None,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True,encoding="utf-8",errors="replace")
                for line in proc.stdout:LOGS.put(line.rstrip())
                code=proc.wait();LOGS.put(f"[exit code {code}]")
                self.status.set("Completed." if code==0 else f"Failed (exit {code}).")
            except Exception as e:LOGS.put("ERROR: "+str(e));self.status.set("Failed.")
        threading.Thread(target=job,daemon=True).start()
    def install(self,name):
        p=self.project_dir()
        if p is None:return
        req=ROOT/name
        if not req.exists():messagebox.showerror("Missing file",str(req));return
        if messagebox.askyesno("Install dependencies",f"{name} install karna hai? Large downloads ho sakte hain."):
            self.run(self.py()+["-m","pip","install","-r",str(req)],p)
    def install_core(self):self.install("requirements.txt")
    def install_transcription(self):self.install("requirements-transcription.txt")
    def install_tts(self):self.install("requirements-tts.txt")
    def transcribe(self):
        p=self.project_dir();a=Path(self.audio.get())
        if p is None:return
        if not a.is_file():messagebox.showerror("Audio missing","Recording select karein.");return
        s=self.script("transcribe.py")
        if s:self.run(self.py()+[str(s),str(a),"--output-dir",str(p/"transcript"),"--model",self.whisper.get(),"--language",self.lang.get()],p)
    def draft(self):
        p=self.project_dir()
        if p is None:return
        s=self.script("transcript_to_board.py");t=p/"transcript"/"transcript.json"
        if not t.is_file():messagebox.showerror("Transcript missing","Pehle transcription run karein.");return
        if s:self.run(self.py()+[str(s),str(t),"--output",str(p/"board.draft.json")],p)
    def validate(self):
        p=self.project_dir()
        if p is None:return
        s=self.script("check_board.py")
        if s:self.run(self.py()+[str(s),str(p)],p)
    def tts(self):
        p=self.project_dir()
        if p is None:return
        s=self.script("tts.py")
        if s:self.run(self.py()+[str(s),"--board",str(p),"--lang",self.lang.get(),"--voice",self.voice.get(),"--threads","2","--out-dir",str(p/"out")],p)
    def render(self):
        p=self.project_dir()
        if p is None:return
        s=self.script("render.py")
        if s:self.run(self.py()+[str(s),str(p)],p)
    def qa(self):
        p=self.project_dir()
        if p is None:return
        s=self.script("qa_check.py")
        if s:self.run(self.py()+[str(s),str(p/"out"/"final.mp4")],p)
    def logline(self,x):
        self.log.configure(state="normal");self.log.insert("end",x+"\n");self.log.see("end");self.log.configure(state="disabled")
    def _drain(self):
        while not LOGS.empty():self.logline(LOGS.get())
        self.after(120,self._drain)

if __name__=="__main__":Desktop().mainloop()
