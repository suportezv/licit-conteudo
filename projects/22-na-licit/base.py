# Motor da serie Na Licit: tela real do app em cartao, camera sobre a tela, marca-texto no tempo da fala, legenda, som e assinatura.
import sys,json,subprocess,os,math
from PIL import Image,ImageDraw,ImageFont,ImageChops
R='/home/user/licit-conteudo/'; F=R+'assets/fonts/Sora-Variable.ttf'; FPS=30; W,H=1080,1920
GRAF=(16,18,24); FLO=(36,61,50); LIM=(168,242,122); BR=(255,255,255); AP=(89,97,110); SUP=(244,246,249); AL=(196,58,48)
X=['ffmpeg','-nostdin','-v','error','-y']; os.makedirs('tmp',exist_ok=True); _f={}
def font(s,w=500):
    if (s,w) not in _f: f=ImageFont.truetype(F,s); f.set_variation_by_axes([w]); _f[(s,w)]=f
    return _f[(s,w)]
cl=lambda x:min(max(x,0),1); ease=lambda x:1-(1-cl(x))**3
io=lambda x:(lambda c:c*c*(3-2*c))(cl(x))
def back(x,s=1.3): x=cl(x)-1; return x*x*((s+1)*x+s)+1
def dur(p): return float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',p]).decode())
def nivela(a,b):
    subprocess.run(X+['-i',a,'-ar','48000','-ac','1','tmp/x.wav'],timeout=60)
    m=float(subprocess.run(['ffmpeg','-nostdin','-i','tmp/x.wav','-af','volumedetect','-f','null','-'],capture_output=True,text=True,timeout=60).stderr.split('mean_volume:')[1].split('dB')[0])
    subprocess.run(X+['-i','tmp/x.wav','-af',f'volume={-21-m:.2f}dB,alimiter=limit=0.8:level=0',b],timeout=60)
class Peca:
    def __init__(s,seg,gap=0.12):
        s.seg=seg; s.S={}; s.words=[]; t=0.25
        for k in seg:
            nivela(f'audio/{k}.mp3',f'tmp/{k}.wav'); s.S[k]=t
            for x in s.w(k): s.words.append((t+x['start'],t+x['end'],x['text']))
            t=t+s.w(k)[-1]['end']+0.12+gap
        s.T0=t
    def w(s,k): return json.load(open(f'audio/{k}.json'))
    def at(s,k,p,fim=False,occ=1):
        n=0
        for x in s.w(k):
            if x['text'].lower().strip('.,:?!').startswith(p):
                n+=1
                if n==occ: return s.S[k]+x['end' if fim else 'start']
        raise SystemExit(f'ancora {k} {p}')
grade=Image.new('RGBA',(W,H),(0,0,0,0)); _g=ImageDraw.Draw(grade)
for _x in range(0,W,90): _g.line((_x,0,_x,H),fill=(255,255,255,9))
for _y in range(0,H,90): _g.line((0,_y,W,_y),fill=(255,255,255,9))
def fundo(c=GRAF): im=Image.new('RGB',(W,H),c); im.paste(grade,(0,0),grade); return im
def pill(im,cx,cy,t,s=44,fg=GRAF,bg=LIM,k=1):
    if k<=0: return
    d=ImageDraw.Draw(im); f=font(max(8,int(s*k)),600); w=d.textlength(t,font=f); h=f.size
    d.rounded_rectangle((cx-w/2-40*k,cy-h/2-22*k,cx+w/2+40*k,cy+h/2+22*k),(h+44*k)//2,fill=bg); d.text((cx,cy),t,font=f,fill=fg,anchor='mm')
_mk={}
def masc(w,h,r):
    if (w,h,r) not in _mk: m=Image.new('L',(w*2,h*2),0); ImageDraw.Draw(m).rounded_rectangle((0,0,w*2-1,h*2-1),r*2,fill=255); _mk[(w,h,r)]=m.resize((w,h),Image.LANCZOS)
    return _mk[(w,h,r)]
def lerp(a,b,k): return tuple(x+(y-x)*k for x,y in zip(a,b))
def camera(img,box,w=960,h=1290,marcas=(),t=0):
    """box=(x,y,largura) em px da tela; marcas=[(instante,(x0,y0,x1,y1),duracao)] vira marca-texto limao"""
    x,y,bw=box; bh=bw*h/w; q=w/bw; o=img.resize((w,h),Image.BICUBIC if bw>w else Image.BICUBIC,box=(x,y,x+bw,y+bh))
    a=[m for m in marcas if t>=m[0]]
    if a:
        l=Image.new('RGB',(w,h),BR); d=ImageDraw.Draw(l)
        for tt,(x0,y0,x1,y1),du in a: k=ease((t-tt)/du); d.rounded_rectangle(((x0-x)*q,(y0-y)*q,(x0+(x1-x0)*k-x)*q,(y1-y)*q),8,fill=LIM)
        o=ImageChops.multiply(o,l)
    return o
def cartao(im,o,x,y,r=40):
    x,y=int(x),int(y); d=ImageDraw.Draw(im); d.rounded_rectangle((x-6,y-6,x+o.width+6,y+o.height+6),r+6,fill=(58,64,74)); im.paste(o,(x,y),masc(o.width,o.height,r))
def foto(p,z,cx=.5,cy=.5,dy=0):
    a=foto.c.setdefault(p,Image.open(p).convert('RGB')); w=a.width/z; h=w*H/W
    if h>a.height: h=a.height/z; w=h*W/H
    x=min(max(cx*a.width-w/2,0),a.width-w); y=min(max(cy*a.height-h/2,0),a.height-h); return a.resize((W,H),Image.BICUBIC,box=(x,y,x+w,y+h)),(x,y,W/w)
foto.c={}
_gr=Image.new('L',(1,H)); _gr.putdata([int(max(cl((420-y)/420)*160,cl((y-1250)/420)*235)) for y in range(H)]); _gr=_gr.resize((W,H))
def sombra(im): im.paste(Image.new('RGB',(W,H),GRAF),(0,0),_gr); return im
def ts(x): return f"{int(x//3600)}:{int(x%3600//60):02d}:{x%60:05.2f}"
def render(P,CEN,eventos,FIX,OUT,so=None):
    T0=P.T0; LEAD=0.45; nivela('audio/n6.mp3','tmp/n6.wav'); f5=P.w('n6'); tw=lambda p,fim=False:[x['end' if fim else 'start'] for x in f5 if x['text'].lower().startswith(p)][0]
    if so is not None:
        for t in so: i=max(j for j,(a,_) in enumerate(CEN) if t>=a); CEN[i][1](t).save(f'tmp/q_{t:05.2f}.png')
        return
    words=P.words+[(T0+LEAD+x['start'],T0+LEAD+x['end'],x['text']) for x in f5]
    A=(LEAD-0.1,LEAD+tw('cnpj',True),LEAD+tw('grátis')-0.05,LEAD+f5[-1]['end']+0.25); DA=A[3]+2.1; FIM=T0+DA
    ass=subprocess.Popen(['/usr/bin/python3',R+'projects/15-ads-pack02/assinatura2.py','tmp/ass.mp4']+[f'{v:.2f}' for v in A+(DA,)])
    p=subprocess.Popen(X+['-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-crf','16','-preset','veryfast','-pix_fmt','yuv420p','tmp/corpo.mp4'],stdin=subprocess.PIPE)
    for n in range(round(T0*FPS)):
        t=n/FPS; i=max(j for j,(a,_) in enumerate(CEN) if t>=a); a,fn=CEN[i]; im=fn(t); z=1+min(.009*(t-a),.06); im=im.resize((W,H),Image.BICUBIC,box=(W/2-W/2/z,H*.45-H*.45/z,W/2+W/2/z,H*.45+H*.55/z))
        if i>0 and t-a<0.4:
            k=ease((t-a)/0.4); ant=CEN[i-1][1](a); s=1-0.06*k; an=ant.resize((int(W*s),int(H*s)),Image.BILINEAR); b=Image.new('RGB',(W,H)); b.paste(an,((W-an.width)//2,(H-an.height)//2)); b=Image.blend(b,Image.new('RGB',(W,H)),0.55*k); b.paste(im,(0,int(H*(1-k)))); im=b
        p.stdin.write(im.tobytes())
    p.stdin.close(); p.wait(); ass.wait()
    open('tmp/l.txt','w').write("file 'corpo.mp4'\nfile 'ass.mp4'\n")
    sub=["[Script Info]\nScriptType: v4.00+\nPlayResX: 1080\nPlayResY: 1920\nWrapStyle: 2\n\n[V4+ Styles]\nFormat: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding\nStyle: L,Sora,62,&H00FFFFFF,&H00FFFFFF,&H00181210,&H80000000,1,0,0,0,100,100,-1,0,1,6,2,2,60,60,150,1\n\n[Events]\nFormat: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text\n"]; blk=[]
    def flush():
        if blk: sub.append(f"Dialogue: 0,{ts(blk[0][0])},{ts(blk[-1][1]-0.02)},L,,0,0,0,,{' '.join(w for _,_,w in blk)}\n"); blk.clear()
    for a,b,w in words:
        w=FIX.get(w,w)
        if blk and (a-blk[-1][1]>0.35 or len(blk)>=4 or sum(len(x[2]) for x in blk)+len(w)>22 or blk[-1][2][-1] in '.?!:'): flush()
        blk.append((a,b,w))
    flush(); open('tmp/l.ass','w').write(''.join(sub))
    sys.path.insert(0,R+'assets/sfx/licit'); import kit
    ev=kit.eventos(eventos+[('fecho',T0+0.1,1),('teclas',T0+A[0]+0.2,.9),('nota_sol',T0+A[2],.9)])
    cmd=X[:]; fc=[]; mix=[]
    for i,k in enumerate(P.seg+['n6']): cmd+=['-i',f'tmp/{k}.wav']; fc.append(f"[{i}]adelay={int((P.S[k] if k in P.S else T0+LEAD)*1000)}:all=1[a{i}]"); mix.append(f'[a{i}]')
    n=len(P.seg)+1
    for j,(nm,tt,v) in enumerate(ev): cmd+=['-i',nm]; fc.append(f"[{n+j}]volume={v},adelay={int(max(tt,0)*1000)}:all=1[e{j}]"); mix.append(f'[e{j}]')
    cmd+=['-stream_loop','-1','-i',R+'remotion/public/trilha-tech-warm-33s.mp3']; fc.append(f"[{n+len(ev)}]volume=0.13,atrim=0:{FIM},afade=t=in:d=1,afade=t=out:st={FIM-1.5}:d=1.5[m]"); mix.append('[m]')
    fc.append(''.join(mix)+f"amix=inputs={len(mix)}:normalize=0:duration=longest,atrim=0:{FIM},alimiter=limit=0.8:level=0[o]")
    subprocess.run(cmd+['-filter_complex',';'.join(fc),'-map','[o]','-ar','48000','tmp/a.wav'],timeout=300,check=True)
    subprocess.run(X+['-f','concat','-safe','0','-i','tmp/l.txt','-i','tmp/a.wav','-vf',f"ass=tmp/l.ass:fontsdir={R}assets/fonts",'-c:v','libx264','-crf','18','-preset','fast','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',OUT],timeout=900,check=True)
    sys.path.insert(0,R+'projects/20-janeiro'); import nivel; nivel.nivel(OUT); print('dur',dur(OUT),round(T0,2))
