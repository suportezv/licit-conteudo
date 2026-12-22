import sys,os; os.chdir(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0,'..'); from base import *
P=Peca(['n1','n2','n3','n4','n5','n6b']); at=P.at; S=P.S; L=lambda n:Image.open(f'telas/{n}.png').convert('RGB')
CAPA,TOPO,MEIO,FIMC,PG=L('h_capa'),L('h_topo'),L('h_meio'),L('h_fim'),L('p15g'); q=3.527; r=lambda *a:tuple(v*q for v in a)
tV=at('n1','vencida'); tB=S['n2']-.05; tRe=at('n2','reforma'); tVal=at('n2','5' if any(x['text']=='5' for x in P.w('n2')) else 'cinco')
tC=S['n3']-.05; tSim=at('n3','sim'); tEx=at('n3','exceção'); tD=S['n4']-.05; tDa=at('n4','venceu'); tAt=at('n4','atualizada')
tE=S['n5']-.05; tPq=at('n5','página'); tCl=at('n5','clico'); tGr=at('n5','grifado'); tF=S['n6b']-.05; tp=[at('n6b',x) for x in('pergunta','confere','decide')]
CAR=Image.new('RGBA',(620,210),(0,0,0,0)); _d=ImageDraw.Draw(CAR); _d.rounded_rectangle((8,8,612,202),26,outline=AL+(255,),width=12); _d.text((310,105),'VENCIDA',font=font(118,700),fill=AL+(255,),anchor='mm'); CAR=CAR.rotate(14,expand=True,resample=Image.BICUBIC)
def cA(t):
    im,(x,y,e)=foto('../fotos/pergunta.png',1.0+.035*t,.62,.5); sombra(im); pill(im,W/2,215,'Na Licit',44)
    if t>=tV:
        k=cl((t-tV)/.12); z=1.9-.9*k; fx=(742-x)*e; fy=(770-y)*e; w=int(CAR.width*.62*z*e/1.27); c=CAR.resize((w,int(w*CAR.height/CAR.width)),Image.BILINEAR); c.putalpha(c.getchannel('A').point(lambda v:int(v*k*.94))); im.paste(c,(int(fx-c.width/2),int(fy-c.height/2)),c)
    return im
def quadro(t,t0,rot,o,bg=GRAF):
    im=fundo(bg); pill(im,W/2,190,rot,44); cartao(im,o,60,280+160*(1-ease((t-t0)/.45))); return im
def cB(t):
    k=io((t-tRe+.2)/1.2); m=[(tRe,r(60,332,430,361),.9),(tVal,r(60,373,270,398),.6)]
    im=quadro(t,tB,'Edital de verdade',camera(CAPA,lerp((60,460,1610),(150,960,1500),k),marcas=m,t=t))
    if t>=tVal-.05: kk=back((t-tVal+.05)/.35); pill(im,W/2,1570,'R$ 5.405.586,88',76,k=kk)
    return im
def cC(t):
    # a resposta aparece no tempo da fala: antes do "sim" ela fica coberta pelo fundo do proprio painel
    o=TOPO.copy(); d=ImageDraw.Draw(o)
    a=S['n3']+.1
    if t<tSim-.12:
        d.rectangle(r(56,262,464,766),fill=o.getpixel((int(75*q),int(260*q))))
        for i in range(3): yy=300*q-10*max(0,math.sin((t*7)-i*.9)); d.ellipse((90*q+i*70,yy,90*q+i*70+34,yy+34),fill=(130,138,148))
    k=io((t-tSim+.25)/1.0); im=quadro(t,tC,'A pergunta no chat da Licit',camera(o,lerp(lerp((194,330,1467),(420,960,1130),k),(420,1500,1130),io((t-tEx+.75)/.8)),marcas=[(tSim,r(134,303,246,328),.35),(tEx-.05,r(134,676,372,701),.3),(tEx+.2,r(134,702,342,726),.3)],t=t))
    return im
def cD(t):
    k=io((t-tD)/3.2); dd=(tAt-tDa)/4.2
    M=[r(282,294,400,318),r(154,320,407,344),r(154,346,345,370),r(154,372,361,396)]; m=[(tDa-.15+i*dd,b,dd*1.05) for i,b in enumerate(M)]
    im=quadro(t,tD,'A exceção deste edital',camera(MEIO,lerp((330,560,1330),(440,700,1090),k),marcas=m,t=t))
    return im
def cE(t):
    if t<tCl+.3:
        k=io((t-tE)/1.3); o=FIMC.copy()
        if t>=tCl: ImageDraw.Draw(o).rounded_rectangle(r(136,736,284,767),30,outline=FLO,width=10)
        im=quadro(t,tE,'Onde está escrito?',camera(o,lerp((330,900,1330),(420,1830,900),k),marcas=[(tPq,r(138,737,282,766),.4)],t=t))
        k=ease((t-tPq+.2)/.5); cx=60+(210*q-(420+0))*960/900; cy=280+(752*q-1830)*960/900
        x=cx+330*(1-k)+40; y=cy+420*(1-k)+20; p=1-.12*(cl((t-tCl+.08)/.08)-cl((t-tCl-.08)/.1)); s=1.9*p
        if t>=tPq-.2: ImageDraw.Draw(im).polygon([(x+a*s,y+b*s) for a,b in((0,0),(0,44),(11,34),(19,52),(27,48),(19,31),(33,31))],fill=GRAF,outline=BR,width=4)
        return im
    k=io((t-tCl-.45)/1.1); im=quadro(t,tCl+.05,'Página 15 do edital',camera(PG,lerp((55,480,2480),(500,1010,1800),k),marcas=[(tGr-.55,(690,1272,2262,1330),.4),(tGr-.2,(690,1328,1120,1386),.2)],t=t))
    if t>=tGr-.1:
        kk=back((t-tGr+.1)/.4); y=1130+120*(1-kk); d=ImageDraw.Draw(im); d.rounded_rectangle((90,y,W-90,y+390),36,fill=LIM); d.text((140,y+58),'Item 7.15.2',font=font(36,600),fill=FLO,anchor='lm')
        for i,l in enumerate(('“atualização de documentos','cuja validade tenha expirado','após a data de recebimento','das propostas”')): d.text((140,y+130+i*62),l,font=font(46,600),fill=GRAF,anchor='lm')
    return im
def cF(t):
    im=fundo(FLO); d=ImageDraw.Draw(im); pill(im,W/2,190,'48 páginas',52,k=back((t-tF-.1)/.35)); sai=ease((t-tp[0]+.2)/.35)
    if sai<1:
        for j in range(48):
            kk=back((t-tF-.1-j*.02)/.3)
            if kk<=0: continue
            x=105+(j%8)*112; y=330+(j//8)*190+1700*sai; on=j==14; g=1.12 if on and t>tF+1.15 else 1; w,h=84*kk*g,116*kk*g; cx,cy=x+42,y+58; d.rounded_rectangle((cx-w/2,cy-h/2,cx+w/2,cy+h/2),8,fill=LIM if on and t>tF+1.15 else SUP)
            if kk>.9: [d.line((cx-28,cy-34+m*16,cx+28,cy-34+m*16),fill=(188,196,204) if not(on and t>tF+1.15) else FLO,width=4) for m in range(5)]
    for i,(a,b) in enumerate((('Você pergunta','em português comum'),('Confere na fonte','o trecho grifado no edital'),('Você decide','com a página na mão'))):
        if t<tp[i]-.15: continue
        k=back((t-tp[i]+.15)/.38); y=330+i*380+90*(1-k); on=i==2; d.rounded_rectangle((80,y,W-80,y+330),44,fill=LIM if on else SUP)
        d.ellipse((130,y+95,270,y+235),fill=FLO); cx,cy=200,y+165
        if i==0: d.rounded_rectangle((cx-40,cy-34,cx+40,cy+22),16,fill=BR); d.polygon([(cx-22,cy+18),(cx+4,cy+18),(cx-22,cy+42)],fill=BR); d.text((cx,cy-6),'?',font=font(46,700),fill=FLO,anchor='mm')
        if i==1: d.rectangle((cx-30,cy-42,cx+30,cy+42),fill=BR); [d.line((cx-20,cy-26+j*17,cx+20,cy-26+j*17),fill=(170,178,188),width=5) for j in range(4)]; d.rectangle((cx-22,cy-16,cx+22,cy-3),fill=LIM)
        if i==2: d.line([(cx-34,cy+2),(cx-10,cy+28),(cx+36,cy-26)],fill=LIM,width=15,joint='curve')
        d.text((315,y+130),a,font=font(60,600),fill=GRAF,anchor='lm'); d.text((315,y+212),b,font=font(38),fill=FLO if on else AP,anchor='lm')
    return im
CEN=[(0,cA),(tB,cB),(tC,cC),(tD,cD),(tE,cE),(tF,cF)]
ev=[('carimbo',tV+.1,1),('ar',tB+.15,1),('toque',tRe,.8),('nota',tVal,1),('ar',tC+.15,1),('nota_mi',tSim,1),('papel',tEx,1),('ar',tD+.15,1),('nota_sol',tAt,.9),('ar',tE+.15,1),('clique',tCl,1.2),('papel',tCl+.4,1),('nota',tGr,.9),('ar',tF+.15,1)]+[('papel',x,.9) for x in tp]
FIX={'Proficio':'Profissio','Licit.':'Licit.','15.':'15.'}
if __name__=='__main__': print({k:round(v,2) for k,v in S.items()},round(P.T0,2)); render(P,CEN,ev,FIX,'Licit_NaLicit_Pergunta_v2.mp4',[float(x) for x in sys.argv[1].split(',')] if len(sys.argv)>1 else None)
