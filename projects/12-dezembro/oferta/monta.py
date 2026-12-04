# Anuncio 6 "Quantos voce abriu?": motion em PIL, narracao do Juliano, assinatura padrao do pack.
import json,subprocess,os,math
from PIL import Image, ImageDraw, ImageFont
R='/home/user/licit-conteudo/'; F=R+'assets/fonts/Sora-Variable.ttf'; FPS=30; W,H=1080,1920
GRAF=(16,18,24); FLO=(36,61,50); LIM=(168,242,122); BR=(255,255,255); AP=(89,97,110); SUP=(244,246,249); AL=(196,92,38); CEL=(30,33,42)
X=['ffmpeg','-nostdin','-v','error','-y']; os.makedirs('tmp',exist_ok=True)
_f={}
def font(s,w=500):
    if (s,w) not in _f:
        f=ImageFont.truetype(F,s)
        try: f.set_variation_by_axes([w])
        except Exception: pass
        _f[(s,w)]=f
    return _f[(s,w)]
cl=lambda x:min(max(x,0),1); ease=lambda x:1-(1-cl(x))**3
def back(x,s=1.7): x=cl(x)-1; return x*x*((s+1)*x+s)+1
def dur(p): return float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',p]).decode())
def nivela(src,dst):
    subprocess.run(X+['-i',src,'-ar','48000','-ac','1','tmp/x.wav'],timeout=60)
    m=subprocess.run(['ffmpeg','-nostdin','-i','tmp/x.wav','-af','volumedetect','-f','null','-'],capture_output=True,text=True,timeout=60).stderr
    mean=float(m.split('mean_volume:')[1].split('dB')[0])
    subprocess.run(X+['-i','tmp/x.wav','-af',f'volume={-21-mean:.2f}dB,alimiter=limit=0.8',dst],timeout=60)
import sys
EP=sys.argv[1]
N2={'c':'n2c','d':'n2d'}.get(EP,'n2')
SEG=[EP+'1',N2]; GAP=0.12; S={}; words=[]; t=0.35
Wd=lambda k:json.load(open(f'audio/{k}.json'))
for k in SEG:
    nivela(f'audio/{k}.mp3',f'tmp/{k}.wav'); S[k]=t
    for x in Wd(k): words.append((t+x['start'],t+x['end'],x['text']))
    t+=dur(f'tmp/{k}.wav')+GAP
def at(k,word,fim=False,occ=1):
    n=0
    for w in Wd(k):
        if w['text'].lower().strip('.,:?!').startswith(word):
            n+=1
            if n==occ: return S[k]+w['end' if fim else 'start']
    raise SystemExit(f'ancora {k} {word}')
T0=t; LEAD=0.6
nivela('audio/n5.mp3','tmp/n5.wav'); f5=Wd('n5'); tw=lambda p,fim=False:[x['end' if fim else 'start'] for x in f5 if x['text'].lower().startswith(p)][0]
for x in f5: words.append((T0+LEAD+x['start'],T0+LEAD+x['end'],x['text']))
T_CAMPO=LEAD-0.1; T_DIG=LEAD+tw('cnpj',True); T_PIL=LEAD+tw('teste')-0.05; T_URL=LEAD+f5[-1]['end']+0.25; DASS=T_URL+2.3
subprocess.run(['/usr/bin/python3','/home/user/licit-conteudo/projects/10-ads-dezembro/assinatura.py','tmp/ass.mp4']+[f'{v:.2f}' for v in (T_CAMPO,T_DIG,T_PIL,T_URL,DASS)],timeout=600)
FIM=T0+DASS
grade=Image.new('RGBA',(W,H),(0,0,0,0)); g=ImageDraw.Draw(grade)
for x in range(0,W,90): g.line((x,0,x,H),fill=(255,255,255,9))
for y in range(0,H,90): g.line((0,y,W,y),fill=(255,255,255,9))
def fundo(c=GRAF):
    im=Image.new('RGB',(W,H),c); im.paste(grade,(0,0),grade); return im
def pill(d,cx,cy,t,f,fg=GRAF,bg=LIM,pad=(44,22)):
    w=d.textlength(t,font=f); h=f.size
    d.rounded_rectangle((cx-w/2-pad[0],cy-h/2-pad[1],cx+w/2+pad[0],cy+h/2+pad[1]),(h+2*pad[1])//2,fill=bg); d.text((cx,cy),t,font=f,fill=fg,anchor='mm')

# ---------- ancoras
K=EP+'1'; tA=S[K]; tB=S[N2]-0.1 if EP!='d' else at(N2,'tem')-0.25; tTri=at(N2,'30'); tDez=at(N2,'dezembro'); tCar=at(N2,'cartão'); DL={'c':'até 31/dez','d':'em dezembro'}.get(EP,'até 19/dez')
NUM=8 if EP=='a' else 1; ROT='dias para 19/dez' if NUM>1 else 'dia: é até amanhã'
def cenaA(t):
    im=fundo(FLO); d=ImageDraw.Draw(im)
    pill(d,W/2,300,'Oferta de lançamento',font(46,600))
    k=ease((t-0.15)/1.1); n=int(round(19-(19-NUM)*k)) if NUM>1 else int(round(19-18*k))
    x0,y0,x1,y1=240,520,840,1240
    d.rounded_rectangle((x0,y0,x1,y1),40,fill=SUP); d.rounded_rectangle((x0,y0,x1,y0+150),40,fill=GRAF); d.rectangle((x0,y0+110,x1,y0+150),fill=GRAF)
    d.text((W/2,y0+75),'Faltam',font=font(56,600),fill=BR,anchor='mm')
    fl=(t*6)%1 if k<1 else 0
    d.text((W/2,y0+400-int(60*fl)),str(n),font=font(330,600),fill=GRAF,anchor='mm')
    d.text((W/2,y1-90),ROT,font=font(48,600),fill=FLO,anchor='mm')
    for xx in (x0+130,x1-130): d.rounded_rectangle((xx-18,y0-40,xx+18,y0+40),18,fill=(60,64,74))
    if k>=1:
        kk=cl((t-1.25)/0.18); s2=1.6-0.6*ease(kk)
        if t>1.25:
            lay=Image.new('RGBA',(620,200),(0,0,0,0)); pill(ImageDraw.Draw(lay),310,100,'Comece até 19/dez',font(60,600),pad=(48,24))
            lay=lay.rotate(-6,resample=Image.BICUBIC).resize((int(620*s2),int(200*s2)),Image.BICUBIC)
            im.paste(lay,(int(W/2-lay.width/2),int(1330-lay.height/2)),lay)
    return im
def cenaC(t):
    im=fundo(FLO); d=ImageDraw.Draw(im)
    pill(d,W/2,300,'Oferta de lançamento',font(46,600))
    x0,y0,x1,y1=240,520,840,1240
    d.rounded_rectangle((x0,y0,x1,y1),40,fill=SUP); d.rounded_rectangle((x0,y0,x1,y0+150),40,fill=GRAF); d.rectangle((x0,y0+110,x1,y0+150),fill=GRAF)
    d.text((W/2,y0+75),'Dezembro',font=font(56,600),fill=BR,anchor='mm')
    for xx in (x0+130,x1-130): d.rounded_rectangle((xx-18,y0-40,xx+18,y0+40),18,fill=(60,64,74))
    tR=at(K,'prorrog'); t31=at(K,'31'); k=ease((t-t31+0.15)/0.35)
    if k<1:
        d.text((W/2,y0+400-int(80*k)),'19',font=font(330,600),fill=(GRAF if k==0 else (110,116,128)),anchor='mm')
    if t>=tR and k<1:
        kk=ease((t-tR)/0.25); d.line((x0+120,y0+520,x0+120+(x1-x0-240)*kk,y0+280),fill=(196,92,38),width=26)
    if k>0:
        lay=Image.new('RGBA',(600,400),(0,0,0,0)); ImageDraw.Draw(lay).text((300,200),'31',font=font(330,600),fill=FLO,anchor='mm')
        lay=lay.resize((int(600*(1.5-0.5*k)),int(400*(1.5-0.5*k))),Image.BICUBIC); lay.putalpha(lay.getchannel('A').point(lambda a:int(a*k)))
        im.paste(lay,(int(W/2-lay.width/2),int(y0+400-lay.height/2)),lay)
    d.text((W/2,y1-90),'novo prazo para começar',font=font(38,600),fill=FLO,anchor='mm')
    if t>=t31+0.5:
        kk=cl((t-t31-0.5)/0.18); s2=1.6-0.6*ease(kk)
        lay=Image.new('RGBA',(620,200),(0,0,0,0)); pill(ImageDraw.Draw(lay),310,100,'Comece até 31/dez',font(60,600),pad=(48,24))
        lay=lay.resize((int(620*s2),int(200*s2)),Image.BICUBIC)
        im.paste(lay,(int(W/2-lay.width/2),int(1330-lay.height/2)),lay)
    return im
def cenaD(t):
    im=fundo(FLO); d=ImageDraw.Draw(im)
    pill(d,W/2,300,'Oferta de lançamento',font(46,600))
    x0,y0,x1,y1=150,480,930,1230
    d.rounded_rectangle((x0,y0,x1,y1),40,fill=SUP); d.rounded_rectangle((x0,y0,x1,y0+130),40,fill=GRAF); d.rectangle((x0,y0+100,x1,y0+130),fill=GRAF)
    d.text((W/2,y0+65),'Dezembro',font=font(52,600),fill=BR,anchor='mm')
    for xx in (x0+150,x1-150): d.rounded_rectangle((xx-18,y0-40,xx+18,y0+40),18,fill=(60,64,74))
    tR=at(K,'recesso'); cw=(x1-x0-60)/7
    for i,dl in enumerate('DSTQQSS'): d.text((x0+30+cw*i+cw/2,y0+170),dl,font=font(30,600),fill=(89,97,110),anchor='mm')
    for dia in range(1,32):
        c=(dia+1)%7; r=(dia+1)//7; cx=x0+30+cw*c+cw/2; cy=y0+240+r*95
        kd=ease((t-0.1-dia*0.025)/0.25)
        if kd<=0: continue
        rec=dia>=24; hoje=dia==18
        if rec and t>=tR+0.04*(dia-24):
            kk=ease((t-tR-0.04*(dia-24))/0.25); d.rounded_rectangle((cx-cw/2+6,cy-40,cx+cw/2-6,cy+40),16,fill=(int(244-(244-200)*kk),int(246-(246-206)*kk),int(249-(249-214)*kk)))
        if hoje: d.ellipse((cx-40,cy-40,cx+40,cy+40),fill=FLO)
        d.text((cx,cy+int(20*(1-kd))),str(dia),font=font(38,600),fill=BR if hoje else ((110,116,128) if rec and t>=tR else GRAF),anchor='mm')
    if t>=tR+0.3:
        d.text((x0+30+cw*5.5,y0+240+4*95+70),'recesso',font=font(30,600),fill=(89,97,110),anchor='mm')
    if t>=tR+0.45:
        kk=cl((t-tR-0.45)/0.18); s2=1.6-0.6*ease(kk)
        lay=Image.new('RGBA',(760,200),(0,0,0,0)); pill(ImageDraw.Draw(lay),380,100,'Comece antes do recesso',font(56,600),pad=(48,24))
        lay=lay.resize((int(760*s2),int(200*s2)),Image.BICUBIC)
        im.paste(lay,(int(W/2-lay.width/2),int(1330-lay.height/2)),lay)
    z=1+0.035*min(t,4)/4; zw,zh=int(W*z),int(H*z)
    return im.resize((zw,zh),Image.BILINEAR).crop(((zw-W)//2,(zh-H)//2,(zw-W)//2+W,(zh-H)//2+H))
def cartao(d,cx,cy):
    d.rounded_rectangle((cx-230,cy-145,cx+230,cy+145),28,fill=(60,64,74)); d.rectangle((cx-230,cy-80,cx+230,cy-30),fill=(30,33,42))
    d.rounded_rectangle((cx-180,cy+10,cx-80,cy+80),12,fill=(200,170,90)); d.text((cx+180,cy+70),'•••• 0000',font=font(34),fill=(200,206,214),anchor='rm')
def cenaB(t):
    im=fundo(); d=ImageDraw.Draw(im)
    k=back((t-tB)/0.4); pill(d,W/2,260+30*(1-k),'30 dias para usar a Licit',font(50,600))
    for i in range(30):
        r,c=divmod(i,6); x=150+c*135; y=420+r*135
        on=t>=tTri+0.05*i
        if t<tB+0.06*i: continue
        kp=back((t-tB-0.06*i)/0.3); y=y+30*(1-kp)
        d.rounded_rectangle((x,y,x+110,y+110),20,fill=LIM if on else (40,44,54))
        d.text((x+55,y+55),str(i+1),font=font(38,600),fill=GRAF if on else (110,116,128),anchor='mm')
    if t>=tDez-0.1:
        kk=back((t-tDez+0.1)/0.35); pill(d,W/2,1160+30*(1-kk),'Para quem começa '+DL,font(44,600),BR,FLO)
    if t>=tCar-0.1:
        kk=ease((t-tCar+0.1)/0.35); cy=1430+60*(1-kk); cartao(d,W/2,cy)
        if t>=tCar+0.25:
            k2=ease((t-tCar-0.25)/0.2); d.line((W/2-260,cy+170,W/2-260+520*k2,cy-170),fill=(196,92,38),width=22)
    return im
CEN=[(0,{'c':cenaC,'d':cenaD}.get(EP,cenaA)),(tB,cenaB)]
p=subprocess.Popen(X+['-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-crf','16','-preset','fast','-pix_fmt','yuv420p','tmp/corpo.mp4'],stdin=subprocess.PIPE)
N=round(T0*FPS)
for n in range(N):
    t=n/FPS; i=max(j for j,(a,_) in enumerate(CEN) if t>=a); a,fn=CEN[i]; im=fn(t)
    if i>0 and t-a<0.4:                                # quem entra sobe por cima; quem sai recua e escurece
        k=ease((t-a)/0.4); ant=CEN[i-1][1](t)
        s=1-0.06*k; an=ant.resize((int(W*s),int(H*s)),Image.BILINEAR); base=Image.new('RGB',(W,H),(0,0,0)); base.paste(an,((W-an.width)//2,(H-an.height)//2))
        base=Image.blend(base,Image.new('RGB',(W,H),(0,0,0)),0.55*k); base.paste(im,(0,int(H*(1-k))))
        ImageDraw.Draw(base,'RGBA').rectangle((0,int(H*(1-k))-40,W,int(H*(1-k))),fill=(0,0,0,70)); im=base
    p.stdin.write(im.tobytes())
p.stdin.close(); p.wait()
open('tmp/l.txt','w').write("file 'corpo.mp4'\nfile 'ass.mp4'\n")
subprocess.run(X+['-f','concat','-safe','0','-i','tmp/l.txt','-c:v','libx264','-crf','16','-preset','fast','-pix_fmt','yuv420p','tmp/v.mp4'],timeout=600)
def ts(x): h=int(x//3600); m=int(x%3600//60); return f"{h}:{m:02d}:{x%60:05.2f}"
sub=["[Script Info]\nScriptType: v4.00+\nPlayResX: 1080\nPlayResY: 1920\nWrapStyle: 2\n\n[V4+ Styles]\nFormat: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding\nStyle: L,Sora,64,&H00FFFFFF,&H00FFFFFF,&H00181210,&H80000000,1,0,0,0,100,100,-1,0,1,6,2,2,60,60,110,1\n\n[Events]\nFormat: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text\n"]
FIX={'Profissiolicite':'Profissio Licit','Profissiolicit':'Profissio Licit','Proficio':'Profissio','Licite,':'Licit,','Licite':'Licit','19':'19','30':'30'}
blk=[]
def flush():
    global blk
    if not blk: return
    sub.append(f"Dialogue: 0,{ts(blk[0][0])},{ts(blk[-1][1]-0.02)},L,,0,0,0,,{' '.join(w for _,_,w in blk)}\n"); blk=[]
for a,b,w in words:
    w=FIX.get(w,w)
    if blk and (a-blk[-1][1]>0.35 or len(blk)>=4 or sum(len(x[2]) for x in blk)+len(w)>22 or blk[-1][2][-1] in '.?!:'): flush()
    blk.append((a,b,w))
flush(); open('tmp/l.ass','w').write(''.join(sub))
Sx=R+'remotion/public/sfx/'; CARIMBO='/home/user/licit-conteudo/projects/10-ads-dezembro/storyboard-r2/audio/carimbo.wav'; TR=R+'remotion/public/trilha-tech-warm-33s.mp3'
ev=([('swell',0.1,0.3),('move',at(K,'prorrog'),0.4),('pop',at(K,'31')-0.15,0.5),(CARIMBO,at(K,'31')+0.5,0.7)] if EP=='c' else [('swell',0.1,0.3)]+[('tique',0.12+0.025*i,0.2) for i in range(0,31,4)]+[('sweep',at(K,'recesso'),0.35),(CARIMBO,at(K,'recesso')+0.45,0.7)] if EP=='d' else [('swell',0.1,0.3)]+[('tique',0.15+0.09*i,0.3) for i in range(12)]+[(CARIMBO,1.3,0.7)])+[('sweep',tB,0.3)]+[('tique',tTri+0.05*i,0.25) for i in range(0,30,3)]+[('pop',tDez,0.45),('move',tCar,0.35),(CARIMBO,tCar+0.3,0.5),('swell',T0+0.05,0.35),('typing',T0+T_CAMPO+0.2,0.3),('pop',T0+T_PIL,0.5),('shimmer',T0+T_URL,0.35)]
CAM=lambda nm:nm if nm.startswith('/') else Sx+nm+'.mp3'
ev=[e for e in ev if os.path.exists(CAM(e[0]))]
cmd=X[:]; fc=[]; mix=[]
for i,k in enumerate(SEG+['n5']):
    cmd+=['-i',f'tmp/{k}.wav']; fc.append(f"[{i}]adelay={int((S[k] if k in S else T0+LEAD)*1000)}:all=1[a{i}]"); mix.append(f'[a{i}]')
n=len(SEG)+1
for j,(nm,tt,vol) in enumerate(ev):
    cmd+=['-i',CAM(nm)]; fc.append(f"[{n+j}]volume={vol},adelay={int(max(tt,0)*1000)}:all=1[e{j}]"); mix.append(f'[e{j}]')
cmd+=['-stream_loop','-1','-i',TR]; mi=n+len(ev)
fc.append(f"[{mi}]volume=0.10,atrim=0:{FIM},afade=t=in:d=1.0,afade=t=out:st={FIM-1.5}:d=1.5[m]"); mix.append('[m]')
fc.append(''.join(mix)+f"amix=inputs={len(mix)}:normalize=0:duration=longest,atrim=0:{FIM},loudnorm=I=-14.6:TP=-1.5:LRA=11,alimiter=limit=0.84[o]")
subprocess.run(cmd+['-filter_complex',';'.join(fc),'-map','[o]','-ar','48000','tmp/a.wav'],timeout=300)
OUT=f'Licit_Oferta_{EP}.mp4'
subprocess.run(X+['-i','tmp/v.mp4','-i','tmp/a.wav','-vf',f"ass=tmp/l.ass:fontsdir={R}assets/fonts",'-c:v','libx264','-crf','18','-preset','medium','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',OUT],timeout=900)
print('dur',dur(OUT),round(T0,2))
