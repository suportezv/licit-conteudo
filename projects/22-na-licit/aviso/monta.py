import sys,os; os.chdir(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0,'..'); from base import *
P=Peca(['n1','n2','n3','n4','n5']); at=P.at; S=P.S; L=lambda n:Image.open(f'telas/{n}.png').convert('RGB'); q=3.527; r=lambda *a:tuple(v*q for v in a)
FO='../../17-capas/fotos/aviso15.png'
C=[(lambda c:c.resize((960,int(c.height*960/c.width)),Image.BICUBIC))(L(n).crop((0,0,1088,650))) for n in ('r2','r3','r4')]
AN2,AN3,TOPO,FIMC=L('h_an2'),L('h_an3'),L('h_topo'),L('h_fim')
tAm=at('n1','amanhã'); tCt=at('n1','cartão'); tTr=at('n1','três'); tB=S['n2']-.05; tCn=at('n2','cnpj'); tLi=at('n2','lista')
tC=S['n3']-.05; tVa=at('n3','valor'); tPz=at('n3','prazo'); tEx=at('n3','exige'); tD=S['n4']-.05; tRp=at('n4','resposta'); tPg=at('n4','página'); tE=S['n5']-.05; t15=at('n5','amanhã')
def num(im,n,t,t0):
    k=back((t-t0-.1)/.35)
    if k>0: d=ImageDraw.Draw(im); a=58*k; d.ellipse((540-a,175-a,540+a,175+a),fill=LIM); d.text((540,175),str(n),font=font(max(8,int(66*k)),700),fill=GRAF,anchor='mm')
def cA(t):
    im,_=foto(FO,1.16+.012*t,.45,.80); sombra(im); d=ImageDraw.Draw(im)
    if t<tTr-.15:
        for tt,x,a,b in ((tAm-.1,300,'15','de janeiro'),(tCt-.1,780,'R$ 0','sem cartão')):
            if t<tt: continue
            k=back((t-tt)/.35); y=1090+80*(1-k); d.rounded_rectangle((x-215,y,x+215,y+300),36,fill=LIM if x<500 else SUP); d.text((x,y+125),a,font=font(150 if x<500 else 118,700),fill=GRAF,anchor='mm'); d.text((x,y+240),b,font=font(42,600),fill=FLO,anchor='mm')
    else:
        for i,x in enumerate(('Ver a sua lista','Abrir um resumo','Tirar uma dúvida')):
            tt=tTr-.15+i*.32
            if t<tt: continue
            k=back((t-tt)/.35); y=1000+i*150+70*(1-k); d.rounded_rectangle((110,y,970,y+130),34,fill=SUP); d.ellipse((140,y+21,228,y+109),fill=LIM); d.text((184,y+65),str(i+1),font=font(50,700),fill=GRAF,anchor='mm'); d.text((265,y+65),x,font=font(50,600),fill=GRAF,anchor='lm')
    return im
CN='00.000.000/0001-00'
def cB(t):
    im=fundo(FLO); num(im,1,t,tB); d=ImageDraw.Draw(im); k=ease((t-tB)/.4); up=io((t-tLi+.35)/.5); y=int(700+300*(1-k)-410*up)
    d.rounded_rectangle((60,y,W-60,y+190),40,fill=SUP); n=int(cl((t-tCn+.35)/.95)*len(CN)); s=CN[:n]; f=font(66,600)
    d.text((110,y+48),'CNPJ da empresa',font=font(32),fill=AP,anchor='lm'); d.text((110,y+122),s,font=f,fill=GRAF,anchor='lm')
    if n<len(CN) or int(t*2.5)%2==0: x=114+d.textlength(s,font=f); d.rectangle((x,y+88,x+5,y+156),fill=FLO)
    if t>=tLi-.2:
        ly=Image.new('RGB',(W,1010),FLO); sc=620*io((t-tLi-.45)/1.5)
        for i,c in enumerate(C):
            k=ease((t-tLi+.15-i*.12)/.45); cartao(ly,c,60,10+i*(c.height+24)-sc+900*(1-k))
        im.paste(ly,(0,510)); g=Image.new('L',(1,140)); g.putdata([int(255*j/140) for j in range(140)]); im.paste(Image.new('RGB',(W,140),FLO),(0,1380),g.resize((W,140)))
    return im
def quadro(t,t0,n,o,bg=GRAF): im=fundo(bg); cartao(im,o,60,280+160*(1-ease((t-t0)/.45))); num(im,n,t,t0); return im
tX=tEx-.75
def cC(t):
    if t<tX:
        a,b,c=(60,520,1500),(60,1380,1250),(60,760,1250); box=lerp(lerp(a,b,io((t-tVa+.65)/.7)),c,io((t-tPz+.35)/.5))
        return quadro(t,tC,2,camera(AN2,box,marcas=[(tVa,(130,1826,560,1912),.35),(tPz,(130,1076,462,1162),.35)],t=t))
    k=ease((t-tX)/.4); im=quadro(tC+9,tC,2,camera(AN3,lerp((60,800,1600),(60,990,1540),io((t-tX)/.9)),marcas=[(tEx-.2,(130,2156,1590,2246),.35),(tEx+.05,(130,2330,1330,2420),.3)],t=t)); return im
def cD(t):
    if t<tPg-.25:
        o=TOPO.copy(); d=ImageDraw.Draw(o)
        if t<tRp-.1:
            d.rectangle(r(56,262,464,766),fill=o.getpixel((int(75*q),int(260*q))))
            if t>tD+1.2:
                for i in range(3): yy=300*q-10*max(0,math.sin((t*7)-i*.9)); d.ellipse((90*q+i*70,yy,90*q+i*70+34,yy+34),fill=(130,138,148))
        k=io((t-tRp+.2)/.6); return quadro(t,tD,3,camera(o,lerp((194,330,1467),(420,960,1130),k),marcas=[(tRp,r(134,303,246,328),.35)],t=t))
    k=io((t-tPg+.25)/.7); return quadro(tD+9,tD,3,camera(FIMC,lerp((330,1200,1330),(420,1830,900),k),marcas=[(tPg+.25,r(138,737,282,766),.35)],t=t))
def cE(t):
    im=fundo(FLO); d=ImageDraw.Draw(im); y0=330+120*(1-ease((t-tE)/.4)); d.rounded_rectangle((60,y0,W-60,y0+1060),48,fill=SUP); d.text((W/2,y0+95),'Janeiro',font=font(76,600),fill=GRAF,anchor='mm'); cw=128
    for i,x in enumerate('DSTQQSS'): d.text((92+cw*i+cw/2,y0+195),x,font=font(36,600),fill=AP,anchor='mm')
    for n in range(1,32):
        c=(n+4)%7; l=(n+4)//7; x=92+cw*c+cw/2; y=y0+290+l*125; dep=ease((t-t15-.3-(n-16)*.02)/.3) if n>15 else 0; cor=tuple(int(v) for v in lerp(GRAF,(196,202,210),dep))
        if n==14: d.ellipse((x-50,y-50,x+50,y+50),outline=FLO,width=6)
        if n==15 and t>=t15-.05: k=back((t-t15+.05)/.35); d.rounded_rectangle((x-62*k,y-62*k,x+62*k,y+62*k),22,fill=LIM)
        d.text((x,y),str(n),font=font(54 if n in(14,15) else 46,700 if n in(14,15) else 500),fill=cor,anchor='mm')
    return im
CEN=[(0,cA),(tB,cB),(tC,cC),(tD,cD),(tE,cE)]
ev=[('nota',tAm,1),('papel',tCt,1),('papel',tTr,.9),('papel',tTr+.32,.8),('ar',tB+.15,1),('teclas',tCn-.35,.8),('papel',tLi,.9),('ar',tC+.15,1),('toque',tVa,.9),('toque',tPz,.9),('papel',tX+.15,.8),('ar',tD+.15,1),('nota_mi',tRp,1),('clique',tPg+.2,1),('ar',tE+.15,1),('nota_sol',t15,1)]
FIX={'Proficio':'Profissio','Licite':'Licit','amanhã,':'amanhã' }
if __name__=='__main__': print({k:round(v,2) for k,v in S.items()},round(P.T0,2)); render(P,CEN,ev,FIX,'Licit_Aviso_AbertaAteAmanha_v1.mp4',[float(x) for x in sys.argv[1].split(',')] if len(sys.argv)>1 else None)
