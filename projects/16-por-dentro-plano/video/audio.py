#!/usr/bin/env python3
"""Pos-narracao em um passo: guarda originais em assets/audio/orig, corta pausa interna > 0,45 s para 0,3 s,
nivela a voz em -19 LUFS e transcreve com tempo por palavra. uso: audio.py [KK ...]"""
import json, os, shutil, subprocess, sys, re
from concurrent.futures import ThreadPoolExecutor
A="assets/audio/"; os.makedirs(A+"orig",exist_ok=True); KEY=os.environ["ELEVENLABS_API_KEY"]
ks=sys.argv[1:] or sorted(f[1:3] for f in os.listdir(A) if re.fullmatch(r"n\d\d\.mp3",f))
def stt(p):
    r=subprocess.run(["curl","-sS","-X","POST","https://api.elevenlabs.io/v1/speech-to-text","-H",f"xi-api-key: {KEY}","-F","model_id=scribe_v1","-F","language_code=por","-F","timestamps_granularity=word","-F","tag_audio_events=false","-F",f"file=@{p}"],capture_output=True,text=True)
    return [{"w":w["text"],"s":round(w["start"],3),"e":round(w["end"],3)} for w in json.loads(r.stdout)["words"] if w.get("type")=="word"]
def um(k):
    o=f"{A}orig/n{k}.mp3"; d=f"{A}n{k}.mp3"; shutil.copy(d,o); w=stt(o); c=[]
    for a,b in zip(w,w[1:]):
        g=b["s"]-a["e"]
        if g>0.45: m=(a["e"]+b["s"])/2; c.append((m-(g-.3)/2,m+(g-.3)/2))
    x=0; keep=[]
    for a,b in c: keep.append(f"between(t,{x:.3f},{a:.3f})"); x=b
    keep.append(f"between(t,{x:.3f},{w[-1]['e']+0.12:.3f})")
    out=subprocess.run(["ffmpeg","-hide_banner","-nostats","-i",o,"-af","ebur128","-f","null","-"],capture_output=True,text=True).stderr
    l=float(re.findall(r"I:\s+(-?[\d.]+) LUFS",out)[-1])
    subprocess.run(["ffmpeg","-nostdin","-v","error","-y","-i",o,"-af",f"aselect='{'+'.join(keep)}',asetpts=N/SR/TB,volume={-19-l:.2f}dB","-ar","44100","-b:a","192k",d],check=True)
    w=stt(d); du=float(subprocess.run(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",d],capture_output=True,text=True).stdout)
    return k,w,round(du,3),len(c)
P=A+"palavras.json"; D=A+"duracoes.json"; pal=json.load(open(P)) if os.path.exists(P) else {}; dur=json.load(open(D)) if os.path.exists(D) else {}
with ThreadPoolExecutor(4) as ex:
    for k,w,du,n in ex.map(um,ks): pal[k]=w; dur[k]=du; print(k,du,"cortes",n,"|"," ".join(x["w"] for x in w))
json.dump(dict(sorted(pal.items())),open(P,"w"),ensure_ascii=False,indent=0); json.dump(dict(sorted(dur.items())),open(D,"w"),indent=0); print("total",round(sum(dur.values()),1))
