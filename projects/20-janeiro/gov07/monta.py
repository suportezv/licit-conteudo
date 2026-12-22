# O governo compra isso #7: camisetas em Dolcinopolis/SP (PNCP 48318182000170-1-000029/2026, pregao 011/2026, SRP, ate 20/01/2027 8h).
import sys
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
SEG=['n1','n2','n3','n4','n5']; GAP=0.12; S={}; words=[]; t=0.35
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
nivela('audio/n6.mp3','tmp/n6.wav'); f5=Wd('n6'); tw=lambda p,fim=False:[x['end' if fim else 'start'] for x in f5 if x['text'].lower().startswith(p)][0]
for x in f5: words.append((T0+LEAD+x['start'],T0+LEAD+x['end'],x['text']))
T_CAMPO=LEAD-0.1; T_DIG=LEAD+tw('cnpj',True); T_PIL=LEAD+tw('grátis')-0.05; T_URL=LEAD+f5[-1]['end']+0.25; DASS=T_URL+2.3
subprocess.run(['/usr/bin/python3','/home/user/licit-conteudo/projects/15-ads-pack02/assinatura2.py','tmp/ass.mp4']+[f'{v:.2f}' for v in (T_CAMPO,T_DIG,T_PIL,T_URL,DASS)],timeout=600)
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
tMe=at('n1','empresa'); tB=S['n2']-0.05; tMau=at('n2','dolcin'); tCom=at('n2','camiseta'); tVal=at('n2','101'); tProp=at('n2','proposta')
tC=S['n3']-0.05; tUm=at('n3','um'); tPl=at('n3','trezentas'); tPv=at('n3','quase'); tCo=at('n3','130'); tCv=at('n3','2.400')
tE=S['n4']-0.05; tAt=at('n4','atestado'); tQt=at('n4','quantidade'); tAm=at('n4','amostra'); tDi=at('n4','cinco')
tD=S['n5']-0.1; tCn=at('n5','você'); tCnF=at('n5','cnpj',True); tVe=min(at('n5','vê'),tCnF+0.55)
PNCP=Image.open('telas/m_pncp.png').convert('RGB')
_ft=Image.open(R+'projects/17-capas/fotos/camiseta.png').convert('RGB'); _ft=_ft.resize((1400,2100),Image.LANCZOS)
from PIL import ImageFilter,ImageOps
_n=Image.new('RGB',(1400,2100)); _n.paste(ImageOps.flip(_ft.crop((0,0,1400,160))),(0,0)); _n.paste(_ft.crop((0,0,1400,1940)),(0,160)); _b=_n.filter(ImageFilter.GaussianBlur(30)); _m=Image.new('L',(1,2100)); _m.putdata([int(255*min(max((190-y)/110,0),1)) for y in range(2100)]); _ft=Image.composite(_b,_n,_m.resize((1400,2100)))
_gr=Image.new('L',(1,H)); _gr.putdata([int(max(max(0,(420-y)/420)*150,min(max((y-1050)/420,0),1)*235)) for y in range(H)]); _gr=_gr.resize((W,H))
rs=lambda v:'R$ '+f'{int(v):,}'.replace(',','.')
def cenaA(t):
    z=1+0.03*t; w=int(1180/z); h=int(w*H/W); cx=700; cy=1050; y0=min(max(cy-h/2,0),2100-h); im=_ft.resize((W,H),Image.BILINEAR,box=(cx-w/2,y0,cx+w/2,y0+h))
    im.paste(Image.new('RGB',(W,H),GRAF),(0,0),_gr); d=ImageDraw.Draw(im)
    pill(d,W/2,215,'O governo compra isso #7',font(42,600))
    for tt,a,b,yy in((tMe-0.1,'Quem disputa','só micro e pequena',1400),):
        if t<tt: continue
        k=back((t-tt)/0.35,1.2); y=yy+50*(1-k); d.rounded_rectangle((90,y,W-90,y+126),30,fill=SUP); d.text((134,y+63),a,font=font(38),fill=AP,anchor='lm'); d.text((W-134,y+63),b,font=font(46,600),fill=FLO,anchor='rm')
    return im
def cenaB(t):
    im=fundo(); d=ImageDraw.Draw(im); k=ease((t-tB)/0.5)
    w=960; sc=w/PNCP.width; pg=PNCP.resize((w,int(PNCP.height*sc)),Image.LANCZOS)
    y=290+500*(1-k); d.rounded_rectangle((52,y-8,W-52,y+pg.height+8),20,fill=(60,64,74)); im.paste(pg,(60,int(y))); d=ImageDraw.Draw(im)
    pill(d,W/2,190,'Aberta no PNCP',font(46,600))
    CH=[(tMau,'Dolcinópolis, São Paulo',None),(tCom,'Camiseta, polo e uniforme',None),(tVal,None,'valor'),(tProp,'Proposta até 20/01, 8h',None)]
    yy=y+pg.height+50
    for i,(tt,txt,tp) in enumerate(CH):
        if t<tt-0.1: continue
        kk=back((t-tt+0.1)/0.35,1.2); yc=yy+i*115+40*(1-kk)
        d.rounded_rectangle((90,yc,W-90,yc+98),24,fill=LIM if tp else SUP); d.text((130,yc+49),txt or rs(101490*ease((t-tt)/0.7)),font=font(56 if tp else 44,600),fill=GRAF,anchor='lm')
    return im
def camisa(d,cx,cy,c,g=None,k=1.0):
    p=[(-22,-40),(-54,-20),(-42,8),(-28,0),(-28,44),(28,44),(28,0),(42,8),(54,-20),(22,-40),(10,-30),(-10,-30)]; d.polygon([(cx+x*k,cy+y*k) for x,y in p],fill=c)
    if g: d.polygon([(cx-14*k,cy-40*k),(cx+14*k,cy-40*k),(cx+3*k,cy-10*k),(cx-3*k,cy-10*k)],fill=g)
def icone(d,n,cx,cy):
    if n==0: camisa(d,cx,cy,(70,150,80))
    if n==1: camisa(d,cx,cy,(48,56,70))
    if n==2: camisa(d,cx,cy,FLO,LIM)
    if n==3: camisa(d,cx,cy,(28,92,170)); d.text((cx,cy+8),'10',font=font(30,700),fill=BR,anchor='mm')
    if n==4: d.rounded_rectangle((cx-22,cy-46,cx+8,cy+36),10,fill=(200,60,50)); d.rounded_rectangle((cx-22,cy+8,cx+38,cy+40),16,fill=(200,60,50)); d.rectangle((cx-22,cy-34,cx+8,cy-24),fill=BR)
ITN=[('Camiseta de campanha','272 unidades',21577.76),('Camiseta manga curta','250 unidades',16007.5),('Camisa polo','360 unidades',21970.8),('Camisa de jogo','130 unidades',6981),('Meião esportivo','130 unidades',2421.9)]
ICO=[0,1,2,3,4]
def cenaC(t):
    im=fundo(); d=ImageDraw.Draw(im); pill(d,W/2,190,'13 itens, disputa separada',font(44,600))
    foco=2 if tPl-0.1<=t<tCo-0.1 else 4 if t>=tCo-0.1 else None
    for i,(a,b,v) in enumerate(ITN):
        tt=tC+0.12+0.1*i
        if t<tt: continue
        k=back((t-tt)/0.35,1.1); y=310+i*222+60*(1-k); on=(foco==i) or (foco is None and t>=tUm and i==int((t-tUm)/0.16)%5)
        q=1.0 if on else 0.0; bg=LIM if on else SUP; dx=18 if on else 0
        d.rounded_rectangle((90-dx,y-dx/3,W-90+dx,y+196+dx/3),34,fill=bg); d.ellipse((124,y+34,252,y+162),fill=BR); icone(d,ICO[i],188,y+98)
        d.text((290,y+66),a,font=font(44,600),fill=GRAF,anchor='lm'); d.text((290,y+130),b,font=font(34),fill=FLO if on else AP,anchor='lm')
        tv=tPv if i==2 else tCv if i==4 else 1e9
        if t>=tv-0.1: d.text((W-126,y+130),rs(v*ease((t-tv+0.1)/0.5)),font=font(50,700),fill=GRAF,anchor='rm')
    if t>tC+.8: d.text((W/2,1462),'e mais 8 itens no edital',font=font(38,600),fill=LIM,anchor='mm')
    return im
def cenaE(t):
    im=fundo(FLO); d=ImageDraw.Draw(im); pill(d,W/2,190,'O que separar antes',font(46,600))
    for tt,t2,a,b,c,pg,y0 in((tE+0.15,tQt-0.1,'1 atestado','de uniforme ou roupa personalizada','sem quantidade mínima','Edital, p. 6',330),(tAm-0.25,tDi-0.1,'1 amostra','de quem ficar em 1º no item','5 dias úteis','Edital, p. 5',890)):
        if t<tt: continue
        k=back((t-tt)/0.4,1.2); y=y0+70*(1-k); d.rounded_rectangle((90,y,W-90,y+510),40,fill=SUP); d.text((140,y+98),a,font=font(84,600),fill=GRAF,anchor='lm'); d.text((140,y+190),b,font=font(40),fill=AP,anchor='lm')
        if t>=t2: kk=back((t-t2)/0.35,1.2); d.rounded_rectangle((140,y+256+20*(1-kk),W-140,y+376+20*(1-kk)),28,fill=LIM); d.text((W/2,y+316+20*(1-kk)),c,font=font(54,600),fill=GRAF,anchor='mm')
        d.text((140,y+444),pg,font=font(36,600),fill=FLO,anchor='lm')
    return im
CNPJ='12.345.678/0001-90'
LST=[('Prefeitura de Dolcinópolis/SP','Camisetas e uniformes','R$ 101.490','até 20/01'),('Prefeitura de Marcelândia/MT','Camisetas personalizadas','R$ 232.491','até 18/01'),('Prefeitura de Campina Grande do Sul/PR','Camisetas personalizadas','R$ 134.450','até 29/01')]
tEx=10**6; tDoc=10**6; tPg=10**6
def cenaD(t):
    im=fundo(); d=ImageDraw.Draw(im); pill(d,W/2,190,'profissiolicit.ai',font(44,600))
    if t<tEx:
        d.rounded_rectangle((60,290,W-60,1500),40,fill=SUP)
        d.text((110,350),'Licitações para sua empresa.',font=font(50,600),fill=GRAF); d.text((110,428),'Digite o CNPJ',font=font(32),fill=AP)
        d.rounded_rectangle((110,480,W-110,580),20,outline=FLO,width=4,fill=BR)
        n=int(len(CNPJ)*cl((t-tCn)/max(tCnF-tCn,0.4))); d.text((144,504),CNPJ[:n]+('|' if n<len(CNPJ) and int(t*4)%2 else ''),font=font(42),fill=GRAF)
        pr=cl((t-tCnF)/0.15)-cl((t-tCnF-0.15)/0.2); d.rounded_rectangle((110+6*pr,610+4*pr,W-110-6*pr,710-4*pr),20,fill=FLO); d.text((W/2,660),'Ver licitações abertas',font=font(36,600),fill=BR,anchor='mm')
        y=760
        for i,(a,b,c,e) in enumerate(LST):
            k=back((t-tVe-0.3*i)/0.35,1.2)
            if t>=tVe+0.3*i:
                yy=y+50*(1-k); d.rounded_rectangle((110,yy,W-110,yy+205),20,fill=BR,outline=(220,224,230),width=2)
                d.text((144,yy+24),a,font=font(28),fill=AP); d.text((144,yy+66),b,font=font(40,600),fill=GRAF); d.text((144,yy+132),f'{c}  ·  {e}',font=font(32),fill=FLO); d.text((W-144,yy+24),'PNCP',font=font(24,600),fill=(150,158,170),anchor='ra')
            y+=225
    else:
        k=back((t-tEx)/0.4,1.2); y=420+70*(1-k)
        d.rounded_rectangle((90,y,W-90,y+330),32,fill=SUP); d.text((140,y+44),'Exigência do edital',font=font(34),fill=AP)
        d.text((140,y+100),'Atestado de',font=font(58,600),fill=FLO); d.text((140,y+172),'capacidade técnica',font=font(58,600),fill=FLO)
        f=font(34,600); tx='Edital, p. 14'; wv=d.textlength(tx,font=f); kp=back((t-tPg)/0.3)
        if t>=tPg: d.rounded_rectangle((140,y+254+8*(1-kp),140+wv+48,y+312+8*(1-kp)),29,fill=LIM); d.text((164,y+263+8*(1-kp)),tx,font=f,fill=GRAF)
        if tPg<=t<tDoc+0.35:
            kk=back((t-tPg-0.1)/0.4,1.2)-ease((t-tDoc)/0.35); py=820+90*(1-kk)+(900*ease((t-tDoc)/0.35))
            pagina(d,170,py,W-170,py+640,640,ease((t-tPg-0.35)/0.35))
        DOCS=[('Certidão federal','válida até 14/03/2027','Em dia',False),('Certidão do FGTS','vence em 3 dias','Vence antes da entrega',True)]
        for i,(a,b,c,al) in enumerate(DOCS):
            tt=tDoc+0.35*i
            if t<tt: continue
            k=back((t-tt)/0.4,1.2); yy=820+300*i+70*(1-k)
            d.rounded_rectangle((90,yy,W-90,yy+260),32,fill=SUP,outline=AL if al else None,width=6 if al else 0)
            d.text((140,yy+36),a,font=font(56,600),fill=FLO); d.text((140,yy+120),b,font=font(36),fill=AP)
            f=font(32,600); wv=d.textlength(c,font=f); d.rounded_rectangle((140,yy+182,140+wv+44,yy+234),26,fill=AL if al else (220,236,226)); d.text((162,yy+190),c,font=f,fill=BR if al else FLO)
    return im

CEN=[(0,cenaA),(tB,cenaB),(tC,cenaC),(tE,cenaE),(tD,cenaD)]
if len(sys.argv)>1:
    for x in sys.argv[1:]:
        x=float(x); i=max(j for j,(a,_) in enumerate(CEN) if x>=a); CEN[i][1](x).save(f'tmp/q_{x:05.1f}.png')
    print(tB,tC,tE,tD,T0); sys.exit()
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
FIX={'meões,':'meiões,','2.400.':'R$ 2.400.','Proficio':'Profissio','Licite,':'Licit,'}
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
sys.path.insert(0,R+'assets/sfx/licit'); import kit; TR=R+'remotion/public/trilha-tech-warm-33s.mp3'
ev=[('papel',tMe,1),('ar',tB+0.15,1),('toque',tCom,.9),('nota',tVal,1),('toque',tProp,.9),('ar',tC+0.15,1),('toque',tUm,1),('nota',tPv,.9),('nota_mi',tCv,.9),('ar',tE+0.15,1),('papel',tAm-.2,.8),('nota_sol',tDi,.8),('ar',tD+0.15,1),('teclas',tCn,1),('papel',tVe,1),('toque',tVe+0.35,.8),('fecho',T0+0.1,1),('teclas',T0+T_CAMPO+0.2,.9),('nota_sol',T0+T_PIL,.9)]
ev=kit.eventos(ev); CAM=lambda nm:nm
cmd=X[:]; fc=[]; mix=[]
for i,k in enumerate(SEG+['n6']):
    cmd+=['-i',f'tmp/{k}.wav']; fc.append(f"[{i}]adelay={int((S[k] if k in S else T0+LEAD)*1000)}:all=1[a{i}]"); mix.append(f'[a{i}]')
n=len(SEG)+1
for j,(nm,tt,vol) in enumerate(ev):
    cmd+=['-i',CAM(nm)]; fc.append(f"[{n+j}]volume={vol},adelay={int(max(tt,0)*1000)}:all=1[e{j}]"); mix.append(f'[e{j}]')
cmd+=['-stream_loop','-1','-i',TR]; mi=n+len(ev)
fc.append(f"[{mi}]volume=0.13,atrim=0:{FIM},afade=t=in:d=1.0,afade=t=out:st={FIM-1.5}:d=1.5[m]"); mix.append('[m]')
fc.append(''.join(mix)+f"amix=inputs={len(mix)}:normalize=0:duration=longest,atrim=0:{FIM},loudnorm=I=-13.9:TP=-1.5:LRA=11,volume=1.6dB,alimiter=limit=0.8:level=0[o]")
subprocess.run(cmd+['-filter_complex',';'.join(fc),'-map','[o]','-ar','48000','tmp/a.wav'],timeout=300)
OUT='Licit_GovCompra07_Camisetas_v1.mp4'
subprocess.run(X+['-i','tmp/v.mp4','-i','tmp/a.wav','-vf',f"ass=tmp/l.ass:fontsdir={R}assets/fonts",'-c:v','libx264','-crf','18','-preset','medium','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',OUT],timeout=900)
print('dur',dur(OUT),round(T0,2))
sys.path.insert(0,R+'projects/20-janeiro'); import nivel; nivel.nivel(OUT)
