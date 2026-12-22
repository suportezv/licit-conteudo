"""Leva um MP4 pronto a -14 LUFS (ganho medido + limitador), sem reencodar o video. uso: nivel.py arq.mp4 ..."""
import subprocess,sys,os
def lufs(p): 
    s=subprocess.run(['ffmpeg','-nostdin','-i',p,'-vn','-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr.split('Summary:')[1].split(); return float(s[s.index('I:')+1])
def nivel(p,alvo=-14.2):
    g=0; o=p+'.t.mp4'; l=lufs(p)
    for _ in range(3):
        g+=alvo-l; subprocess.run(['ffmpeg','-nostdin','-v','error','-y','-i',p,'-c:v','copy','-af',f'volume={g:.2f}dB,alimiter=limit=0.8:level=0:attack=3:release=60','-c:a','aac','-b:a','192k','-movflags','+faststart',o],check=True); l=lufs(o)
        if abs(l-alvo)<.3: break
    os.replace(o,p); print(p,'LUFS',l)
if __name__=='__main__': [nivel(p) for p in sys.argv[1:]]
