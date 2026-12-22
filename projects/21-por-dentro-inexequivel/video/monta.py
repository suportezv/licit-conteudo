# Por Dentro #8 (piloto): planos animados (Omni) + placar e conta desenhados no tempo da fala + narracao do Juliano + assinatura.
import sys,os,glob; os.chdir(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0,'../../22-na-licit'); from base import *
from PIL import ImageFilter
OUT='../Licit_PorDentro08_BaratoDemais_v2.mp4'; VM=(226,72,60)
P=Peca([f'n{i:02d}' for i in range(1,15)],gap=0.06); at=P.at; S=P.S; T0=P.T0
# (inicio, clipe, trecho do clipe em s)  | tempo do clipe corre linear entre c0 e c1 ate o proximo plano
nao=at('n07','não'); pag=at('n09','ia')
SH=[(0,'a1',0,4.3),(S['n02']-.03,'a1<',4.2,.3),(at('n02','a')-.04,'a2',.2,3.6),(at('n02','pelas')-.04,'a3',0,3.2),
(S['n03']-.03,'b1',0,1.8),(at('n03','o')-.04,'b2',0,2.6),(at('n03','você',occ=2)-.04,'b3',0,1.5),(at('n03','ele')-.04,'b1',2.1,3.5),
(S['n04']-.03,'b3',1.2,2.4),(at('n04','você')-.02,'c1',.15,4.0),(S['n05']-.05,'d1',.6,5.0),(S['n06']-.03,'e1',0,4.9),
(S['n07']-.03,'f1',0,1.15),(nao-.12,'f1',1.15,2.3),(S['n08']-.03,'f1',2.4,3.8),(at('n08','madeira')-.06,'g1',.1,2.4),(at('n08','mão')-.04,'g2',.3,2.7),(at('n08','frete')-.04,'g3',.1,2.2),(at('n08','imposto')-.04,'g4',.1,2.4),
(S['n09']-.03,'h1',0,.95),(pag-.1,'h1',.95,3.9),(S['n10']-.03,'i1',0,4.9),(at('n10','com')-.04,'i2',.1,4.9),(S['n11']-.03,'j1',0,4.95),
(S['n12']-.03,'k2',.2,3.9),(at('n12','custo')-.04,'k1',0,2.0),(S['n13']-.03,'l1',0,1.5),(at('n13','o')-.04,'l1',1.5,5.9),(at('n13','a',occ=2)-.04,'l2',.2,3.6),(S['n14']-.05,'l3',.4,3.9)]
E=[len(glob.glob(f'tmp/f/{k}/*.jpg')) for k in ()]
NF={k:len(glob.glob(f'tmp/f/{k}/*.jpg')) for k in {s[1].strip('<') for s in SH}}
IMP=[(at('n08','madeira')+.5,14),(pag+.35,18),(nao+.1,8),(at('n03','80')-.75,10),(at('n04','45')-.2,14)]
MV={'a1':((1.02,.4,.3),(1.22,.35,.25)),'a2':((1.16,.5,.6),(1.02,.5,.5)),'a3':((1.02,.4,.3),(1.2,.6,.45)),'b1':((1.02,.5,.0),(1.02,.5,.0)),'b2':((1.05,.5,.1),(1.3,.55,.12)),'b3':((1.1,.5,.05),(1.4,.45,.08)),
'c1':((1.5,.5,.8),(1.28,.45,.8)),'d1':((1.45,.05,.95),(1.02,.2,.2)),'e1':((1.02,.7,.4),(1.35,.75,.2)),'f1':((1.02,.5,.2),(1.2,.5,.15)),'g1':((1.02,.5,.5),(1.14,.5,.75)),'g2':((1.18,.3,.4),(1.02,.6,.5)),'g3':((1.15,.8,.5),(1.05,.1,.5)),'g4':((1.02,.5,.5),(1.2,.5,.6)),
'h1':((1.02,.6,.4),(1.2,.7,.25)),'i1':((1.02,.4,.4),(1.25,.55,.35)),'i2':((1.0,.5,.5),(1.07,.5,.4)),'j1':((1.3,.6,.0),(1.02,.5,.3)),'k2':((1.02,.4,.4),(1.22,.35,.6)),'k1':((1.2,.5,.1),(1.02,.5,.5)),'l1':((1.0,.47,.5),(1.05,.47,.45)),'l2':((1.02,.45,.3),(1.2,.4,.25)),'l3':((1.02,.6,.4),(1.16,.6,.4))}
def plano(t):
    i=max(j for j,s in enumerate(SH) if t>=s[0]); a,k,c0,c1=SH[i]; b=SH[i+1][0] if i+1<len(SH) else T0; u=(t-a)/(b-a)
    k=k.strip('<')
    if NF[k]: n=min(max(int((c0+(c1-c0)*u)*30)+1,1),NF[k]); im=Image.open(f'tmp/f/{k}/{n:04d}.jpg').convert('RGB')
    else:   # quadro parado com camera: (zoom, foco x, foco y) do inicio ao fim
        m0,m1=MV.get((k,i),MV.get(k,((1.02,.5,.4),(1.14,.5,.4)))); e=u if (b-a)>1.6 else ease(u); im,_=foto(f'q/{k}.png',*[p+(r-p)*e for p,r in zip(m0,m1)])
    z=1+.03*u; dx=dy=0
    for ti,am in IMP:
        if 0<=t-ti<.4: e=am*(1-(t-ti)/.4)**2; dx+=e*math.sin((t-ti)*95); dy+=e*math.cos((t-ti)*80); z+=.02
    w,h=W/z,H/z; x=(W-w)/2+max(min(dx,(W-w)/2),-(W-w)/2); y=(H-h)/2+max(min(dy,(H-h)/2),-(H-h)/2)
    return im.resize((W,H),Image.BICUBIC,box=(x,y,x+w,y+h)),SH[i][1]
def caixa(im,x0,y0,x1,y1,cor=GRAF,al=.86,r=34):
    x0,y0,x1,y1=map(int,(x0,y0,x1,y1))
    if x1-x0<4 or y1-y0<4: return
    m=masc(x1-x0,y1-y0,r).point(lambda v:int(v*al)); im.paste(Image.new('RGB',(x1-x0,y1-y0),cor),(x0,y0),m)
def rs_(v): return f'R$ {v:.0f} mil'
def placar(im,t,ev,yc=1270,dest=None):
    """ev=[(instante,lado,valor)]"""
    vis=[e for e in ev if t>=e[0]]
    for l,nome in ((0,'Você'),(1,'Concorrente')):
        m=[e for e in vis if e[1]==l]
        if not m: continue
        tt,_,v=m[-1]; ant=m[-2][2] if len(m)>1 else v; k=ease((t-tt)/.3); val=ant+(v-ant)*k; menor=v==min(e[2] for e in vis)
        ap=back((t-m[0][0])/.3); x0=50+l*500; y=yc+80*(1-ap); po=1+.06*max(0,1-(t-tt)/.25)
        caixa(im,x0,y-105,x0+480,y+105,LIM if menor else GRAF,.96 if menor else .84); d=ImageDraw.Draw(im); c=GRAF if menor else BR
        d.text((x0+240,y-56),nome,font=font(38,600),fill=c,anchor='mm'); d.text((x0+240,y+26),rs_(val),font=font(int(74*po),600),fill=c,anchor='mm')
CU=[('Madeira',22,(168,242,122)),('Mão de obra',14,(112,190,110)),('Frete',6,(74,140,98)),('Imposto',5,(226,232,228))]
tq=[at('n08','22')-.1,at('n08','14')-.1,at('n08','seis')-.1,at('n08','cinco')-.1]
def conta(im,t,modo):
    y=1150; caixa(im,50,y,W-50,y+300); d=ImageDraw.Draw(im); X0,WW,MX=100,880,52
    vs=[c[1]*ease((t-tq[i])/.35) for i,c in enumerate(CU)] if modo=='soma' else [c[1] for c in CU]
    if modo=='estoque': vs[0]=22-16*io((t-at('n10','comprada'))/1.1)
    tot=sum(vs); est=tot>45.05; n=max([-1]+[i for i in range(4) if t>=tq[i]]) if modo=='soma' else -1
    tit=f'{CU[n][0]} + R$ {CU[n][1]} mil' if n>=0 else ('Seu custo' if modo!='estoque' else 'Com madeira do estoque')
    d.text((X0,y+58),tit,font=font(38,600),fill=BR,anchor='lm'); d.text((W-100,y+60),rs_(tot),font=font(66,600),fill=VM if est else LIM,anchor='rm')
    yb=y+125; d.rounded_rectangle((X0,yb,X0+WW,yb+64),14,fill=(52,57,68)); x=X0
    for (nm,_,c),v in zip(CU,vs):
        w=v/MX*WW
        if w>1: d.rectangle((x,yb,x+w-3,yb+64),fill=c)
        x+=w
    xl=X0+45/MX*WW
    if est: d.rectangle((xl,yb,x,yb+64),fill=VM)
    d.line((xl,yb-16,xl,yb+82),fill=BR,width=6); d.text((xl+20,y+232),'seu preço: R$ 45 mil',font=font(34,600),fill=BR,anchor='rm')
    if modo=='estoque' and tot<32: k=ease((t-at('n10','31'))/.3); f=font(34,600); d.text((X0,y+232),'sobram R$ 14 mil' if k>0 else '',font=f,fill=LIM,anchor='lm')
_car=None
def carimbo(im,t,t0,txt,cx,cy):
    if t<t0: return
    k=1+1.1*(1-cl((t-t0)/.13)); f=font(82,700); w=int(f.getlength(txt))+110; o=Image.new('RGBA',(w,170),(0,0,0,0)); d=ImageDraw.Draw(o); d.rounded_rectangle((6,6,w-7,163),22,fill=(16,18,24,225),outline=VM+(255,),width=11); d.text((w/2,85),txt,font=f,fill=VM+(255,),anchor='mm')
    o=o.rotate(7,expand=True,resample=Image.BICUBIC); o=o.resize((int(o.width*k),int(o.height*k)),Image.BICUBIC); im.paste(o,(int(cx-o.width/2),int(cy-o.height/2)),o)
LA=[(at('n03','90')-.1,0,90),(at('n03','85')-.1,1,85),(at('n03','80')-.1,0,80),(at('n03','70')-.1,1,70),(at('n04','45')-.1,0,45)]
r13=at('n13','descendo'); LB=[(S['n13'],1,60),(at('n13','disputa'),0,56),(at('n13','bateu'),1,54),(at('n13','piso')-.1,0,52),(at('n13','o')-.05,1,48),(r13-.35,1,43),(r13,1,38),(r13+.45,1,33)]
A2,A3=[Image.open(f'../../22-na-licit/aberto/telas/{n}.png').convert('RGB') for n in ('h_an2','h_an3')]; q=3.527
def rec(src,x0,y0,x1,y1,w,mk=None):
    c=src.crop(tuple(int(v*q) for v in (x0,y0,x1,y1))); c=c.resize((w,int(c.height*w/c.width)),Image.LANCZOS); c.paste(BR,(0,0,w,6)); c.paste(BR,(0,c.height-6,w,c.height)); return c
R1=rec(A2,26,494,240,557,960); R2=rec(A3,26,564,451,720,920); _r=Image.new('RGB',(960,R2.height),BR); _r.paste(R2,(0,0)); R2=_r
def marca(o,box,k):
    if k<=0: return o
    l=Image.new('RGB',o.size,BR); x0,y0,x1,y1=box; ImageDraw.Draw(l).rounded_rectangle((x0,y0,x0+(x1-x0)*k,y1),8,fill=LIM); return ImageChops.multiply(o,l)
def linhas(im,t,its,y0=1150):
    for i,(tt,a,b,ds) in enumerate(its):
        if t<tt: continue
        k=back((t-tt)/.3); y=y0+i*150+50*(1-k); caixa(im,50,y,W-50,y+134,LIM if ds else GRAF,.96 if ds else .86,30); d=ImageDraw.Draw(im); c=GRAF if ds else BR; d.text((95,y+67),a,font=font(44,600),fill=c,anchor='lm'); 
        if b=='v': d.ellipse((W-165,y+27,W-85,y+107),fill=LIM); d.line([(W-145,y+68),(W-130,y+84),(W-104,y+52)],fill=GRAF,width=11,joint='curve')
        else: d.text((W-95,y+67),b,font=font(52,600),fill=c,anchor='rm')
def quadro(t):
    im,k=plano(t); d=ImageDraw.Draw(im)
    if k=='a1<':
        c=font(60,600); caixa(im,W/2-110,190,W/2+110,320,GRAF,.8,60); d=ImageDraw.Draw(im)
        for x in (W/2-62,W/2+2): d.polygon([(x,255),(x+52,220),(x+52,290)],fill=LIM)
    if S['n02']<=t<S['n03']-.05: linhas(im,t,[(at('n02','200')-.1,'Mesas escolares','200',0),(at('n02','100')-.1,'Valor estimado','R$ 100 mil',1)])
    if S['n03']-.03<=t<S['n05']-.05: placar(im,t,LA)
    if S['n05']-.05<=t<S['n06']-.03:
        linhas(im,t,[(at('n05','metade')-.1,'Metade do estimado','R$ 50 mil',0)],340); linhas(im,t,[(at('n05','valor')+.1,'Seu lance','R$ 45 mil',1)],1330); d=ImageDraw.Draw(im)
        if t>at('n05','metade'): pill(im,W/2,250,'Regra federal: IN 73/2022, art. 34',34,BR,(40,46,56),k=ease((t-at('n05','metade'))/.3))
    if S['n06']+.9<t<S['n07']-.03: pill(im,W/2,250,'O nome disso é diligência',42,k=back((t-S['n06']-.9)/.3))
    if at('n08','madeira')-.06<=t<S['n09']-.03: conta(im,t,'soma')
    if S['n09']-.03<=t<S['n10']-.03:
        conta(im,t,'fim'); carimbo(im,t,at('n09','desclassificado')-.05,'DESCLASSIFICADO',W/2,900)
    if at('n10','madeira')-.1<=t<at('n10','com')-.04: conta(im,t,'estoque')
    if at('n10','com')-.04<=t<S['n11']-.03: linhas(im,t,[(at('n10','nota')-.1,'Nota fiscal da madeira','v',0),(at('n10','planilha')-.1,'Planilha de custos','v',0)])
    if S['n11']-.03<=t<S['n12']-.03:
        linhas(im,t,[(S['n11']+.3,'Compras e serviços','50%',0),(at('n11','75')-.1,'Obras e engenharia','75%',1)]); pill(im,W/2,250,'Lei 14.133, art. 59, § 4º',34,BR,(40,46,56),k=ease((t-at('n11','75'))/.3) if t>at('n11','75') else 0)
    if at('n12','custo')-.04<=t<S['n13']-.03:
        its=[('Custo',at('n12','custo')),('Frete',at('n12','frete')),('Imposto',at('n12','imposto')),('Lucro',at('n12','lucro'))]; x=50
        for i,(a,tt) in enumerate(its):
            if t>=tt-.08: kk=back((t-tt+.08)/.3); y=1150+50*(1-kk); caixa(im,50+i*247,y,50+i*247+236,y+130,LIM if a=='Lucro' else GRAF,.94,28); ImageDraw.Draw(im).text((50+i*247+118,y+65),a,font=font(42,600),fill=GRAF if a=='Lucro' else BR,anchor='mm')
        if t>=at('n12','esse'): linhas(im,t,[(at('n12','esse'),'Seu piso','R$ 52 mil',1)],1300)
    if S['n13']-.03<=t<at('n13','a',occ=2)-.04: placar(im,t,LB,255)
    if t>=S['n14']-.05:
        k=ease((t-S['n14'])/.35); b=im.resize((216,384)).filter(ImageFilter.GaussianBlur(5)).resize((W,H),Image.BICUBIC); im=Image.blend(im,Image.blend(b,Image.new('RGB',(W,H),FLO),.62),k)
        pill(im,W/2,250,'Antes do lance',44,k=back((t-S['n14'])/.3)); y1=430+900*(1-ease((t-S['n14']-.1)/.45)); cartao(im,marca(R1,(40,112,600,228),ease((t-at('n14','valor'))/.7)),60,y1)
        te=at('n14','exigências')
        if t>te-.35: cartao(im,marca(R2,(28,88,935,316),ease((t-te)/.9)),60,790+800*(1-ease((t-te+.35)/.45)))
    return im
FIX={'"Como':'como','fecha?"':'fecha?','"Confia,':'confia,','jeito".':'jeito.','6.000?':'6 mil?','90.':'90 mil.','85.':'85 mil.','80.':'80 mil.','70.':'70 mil.','14.':'14 mil.','47':'47 mil','45.':'45 mil.','31.':'31 mil.','seis.':'6 mil.','cinco.':'5 mil.','Profisse':'Profissio','Licite,':'Licit,'}
if len(sys.argv)>1:
    for x in sys.argv[1:]: quadro(float(x)).save(f'tmp/q_{float(x):05.1f}.jpg')
    print({k:round(v,1) for k,v in S.items()},round(T0,1)); sys.exit()
# render em quatro partes paralelas
N=round(T0*FPS); LEAD=.45; f5=P.w('n15'); nivela('audio/n15.mp3','tmp/n15.wav'); tw=lambda p,fim=False:[x['end' if fim else 'start'] for x in f5 if x['text'].lower().startswith(p)][0]
A=(LEAD-.1,LEAD+tw('cnpj',True),LEAD+tw('grátis')-.05,LEAD+f5[-1]['end']+.25); DA=A[3]+2.1; FIM=T0+DA
ass=subprocess.Popen(['/usr/bin/python3',R+'projects/15-ads-pack02/assinatura2.py','tmp/ass.mp4']+[f'{v:.2f}' for v in A+(DA,)])
pids=[]; NP=4
for p_ in ([int(x) for x in os.environ['PARTES'].split(',') if x] if 'PARTES' in os.environ else range(NP)):
    pid=os.fork()
    if pid==0:
        a,b=N*p_//NP,N*(p_+1)//NP; w=subprocess.Popen(X+['-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-crf','15','-preset','veryfast','-pix_fmt','yuv420p',f'tmp/p{p_}.mp4'],stdin=subprocess.PIPE)
        for n in range(a,b): w.stdin.write(quadro(n/FPS).tobytes())
        w.stdin.close(); w.wait(); os._exit(0)
    pids.append(pid)
for x in pids: assert os.waitpid(x,0)[1]==0
ass.wait(); open('tmp/l.txt','w').write(''.join(f"file 'p{i}.mp4'\n" for i in range(NP))+"file 'ass.mp4'\n")
sub=["[Script Info]\nScriptType: v4.00+\nPlayResX: 1080\nPlayResY: 1920\nWrapStyle: 2\n\n[V4+ Styles]\nFormat: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding\nStyle: L,Sora,80,&H00FFFFFF,&H00FFFFFF,&H00181210,&H80000000,1,0,0,0,100,100,-1,0,1,7,2,2,50,50,300,1\n\n[Events]\nFormat: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text\n"]; blk=[]
def flush():
    if blk: sub.append(f"Dialogue: 0,{ts(blk[0][0])},{ts(blk[-1][1]-.02)},L,,0,0,0,,{' '.join(('{\\c&H7AF2A8&}'+w+'{\\c&HFFFFFF&}') if any(c.isdigit() for c in w) else w for _,_,w in blk)}\n"); blk.clear()
for a,b,w in P.words+[(T0+LEAD+x['start'],T0+LEAD+x['end'],x['text']) for x in f5]:
    w=FIX.get(w,w)
    if blk and (a-blk[-1][1]>.35 or len(blk)>=3 or sum(len(x[2]) for x in blk)+len(w)>17 or blk[-1][2][-1] in '.?!:,'): flush()
    blk.append((a,b,w))
flush(); open('tmp/l.ass','w').write(''.join(sub))
sys.path.insert(0,R+'assets/sfx/licit'); import kit
ev=kit.eventos([('ar',S['n02']+.3,1),('nota',LA[0][0]+.1,.7),('nota_mi',LA[1][0]+.1,.7),('nota',LA[2][0]+.1,.7),('nota_mi',LA[3][0]+.1,.7),('papel',nao+.1,1.2),('carimbo',at('n09','desclassificado'),1),('nota_sol',at('n10','31'),.9),('nota',at('n11','75'),.8),('nota_sol',at('n12','piso'),.9),('papel',S['n14']+.2,.8),('fecho',T0+.1,1),('teclas',T0+A[0]+.2,.9),('nota_sol',T0+A[2],.9)])
FO=[(i,s) for i,s in enumerate(SH) if s[1]=='h1' and NF['h1']]  # som direto da cena
cmd=X[:]; fc=[]; mix=[]; n=0
for k in P.seg+['n15']: cmd+=['-i',f'tmp/{k}.wav']; fc.append(f"[{n}]adelay={int((S[k] if k in S else T0+LEAD)*1000)}:all=1[x{n}]"); mix.append(f'[x{n}]'); n+=1
for nm,tt,v in ev: cmd+=['-i',nm]; fc.append(f"[{n}]volume={v},adelay={int(max(tt,0)*1000)}:all=1[x{n}]"); mix.append(f'[x{n}]'); n+=1
for i,s in FO:
    if s[1]=='h1' and s[2]==0 or 'audio' not in subprocess.run(['ffprobe','-v','error','-show_entries','stream=codec_type','-of','csv=p=0',f'omni/{s[1]}.mp4'],capture_output=True,text=True).stdout: continue
    du=SH[i+1][0]-s[0]; cmd+=['-i',f'omni/{s[1]}.mp4']; fc.append(f"[{n}:a]atrim={s[2]}:{s[2]+du},asetpts=PTS-STARTPTS,aresample=48000,volume=0.35,afade=t=in:d=0.05,afade=t=out:st={max(du-.25,0):.2f}:d=0.25,adelay={int(s[0]*1000)}:all=1[x{n}]"); mix.append(f'[x{n}]'); n+=1
cmd+=['-stream_loop','-1','-i',R+'remotion/public/trilha-tech-warm-33s.mp3']; fc.append(f"[{n}]volume=0.13,atrim=0:{FIM},afade=t=in:d=0.6,afade=t=out:st={FIM-1.5}:d=1.5[m]"); mix.append('[m]')
fc.append(''.join(mix)+f"amix=inputs={len(mix)}:normalize=0:duration=longest,atrim=0:{FIM},alimiter=limit=0.8:level=0[o]")
subprocess.run(cmd+['-filter_complex',';'.join(fc),'-map','[o]','-ar','48000','-ac','2','tmp/a.wav'],timeout=300,check=True)
subprocess.run(X+['-f','concat','-safe','0','-i','tmp/l.txt','-i','tmp/a.wav','-vf',f"ass=tmp/l.ass:fontsdir={R}assets/fonts",'-c:v','libx264','-crf','19','-preset','fast','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',OUT],timeout=900,check=True)
sys.path.insert(0,R+'projects/20-janeiro'); import nivel; nivel.nivel(OUT); print('dur',dur(OUT),round(T0,2))
