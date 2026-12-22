import sys,os; os.chdir(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0,'..'); from base import *
P=Peca(['n1','n2','n3','n4','n5']); at=P.at; S=P.S; L=lambda n:Image.open(f'telas/{n}.png').convert('RGB'); q=3.527; r=lambda *a:tuple(v*q for v in a)
R4=[L(f'r{i}').crop((0,0,1088,650)) for i in (1,2,3,4)]
def rs(im,w): return im.resize((w,int(im.height*w/im.width)),Image.BICUBIC)
C=[rs(x,960) for x in R4]; HD=L('funil').crop((44,640,756,838)); HD=rs(HD,960)
AN1,AN2=L('h_an1'),L('h_an2'); d=ImageDraw.Draw(AN1); d.rectangle(r(250.5,204,440,227),fill=BR); d.rectangle(r(60,228,440,252),fill=BR)
tNd=at('n1','nada'); tB=S['n2']-.05; tLi=at('n2','lista'); tFz=at('n2','faz'); tC=S['n3']-.05
tc=[at('n3','reforma'),at('n3','restauro'),at('n3','obra')]; tv=[at('n3','27') if any(x['text'].startswith('27') for x in P.w('n3')) else at('n3','vinte'),at('n3','34'),at('n3','28')]
tD=S['n4']-.05; tk=[at('n4','valor'),at('n4','cidade'),at('n4','prazo')]; tE=S['n5']-.05; tRe=at('n5','resumo'); tDe=at('n5','decide'); tPa=at('n5','participar'); tDs=at('n5','descartar')
FORA=['Pneus para ônibus','Merenda escolar','Material de escritório','Uniformes','Remédios','Aluguel de vans']
def cA(t):
    im,_=foto('../fotos/aberto.png',1.0+.03*t,.5,.5); sombra(im); pill(im,W/2,215,'Na Licit',44); d=ImageDraw.Draw(im)
    for i,x in enumerate(FORA):
        tt=.55+i*.3
        if t<tt: continue
        k=back((t-tt)/.35); y=1150+(i//2)*150+60*(1-k); cx=290 if i%2==0 else 790; f=font(38,600); w=d.textlength(x,font=f); sai=ease((t-tNd-i*.06)/.3)
        d.rounded_rectangle((cx-w/2-34,y-48,cx+w/2+34,y+48),26,fill=lerp(SUP,(150,156,166),sai) if 0 else tuple(int(v) for v in lerp(SUP,(128,134,146),sai))); d.text((cx,y),x,font=f,fill=GRAF,anchor='mm')
        if sai>0: d.line((cx-w/2-14,y,cx-w/2-14+(w+28)*sai,y),fill=AL,width=9)
    return im
def cB(t):
    im=fundo(); pill(im,W/2,190,'A lista da sua empresa',44); y0=520-380*io((t-tLi+.1)/2.4)
    for i,c in enumerate((C[3],C[0],C[1],C[2])):
        k=ease((t-tB-.02-i*.07)/.4); y=y0+i*(c.height+24)+500*(1-k)
        if y<H: cartao(im,c,60,y)
    m=Image.new('L',(1,H)); m.putdata([int(255*cl((y-1500)/140)) for y in range(H)]); im.paste(fundo(),(0,0),m.resize((W,H)))
    im.paste(fundo().crop((0,0,W,290)),(0,0)); pill(im,W/2,190,'A lista da sua empresa',44)
    o=HD.copy()
    if t>=tFz-1.3: l=Image.new('RGB',o.size,BR); dd=ImageDraw.Draw(l); k=ease((t-tFz+1.3)/.9); e=960/712; [dd.rectangle((a*e,b*e,(a+(c-a)*k)*e,dy*e),fill=LIM) for a,b,c,dy in ((22,110,672,150),(22,150,232,192))]; o=ImageChops.multiply(o,l)
    cartao(im,o,60,282); return im
NM=['Reforma do Tribunal de Justiça','Restauro do Parque Vila Guilherme','Obra em rodovia, km 2']; VA=[26.8,34.2,28.0]; PR=['15/01','20/01','01/02']
def cC(t):
    im=fundo(FLO); pill(im,W/2,190,'Conta de uma construtora',44); d=ImageDraw.Draw(im); a=max([0]+[i for i in range(3) if t>=tc[i]-.1])
    if t<tc[0]-.1:
        # pilha espiando antes da primeira
        k=ease((t-tC)/.5)
        for i in (2,1,0): c=rs(C[i],960-60*i); cartao(im,c,(W-c.width)/2,420-46*i+700*(1-k))
        for i,(a,b,tt) in enumerate((('O que faz','obras e reformas',at('n3','construtora')),('Onde','São Paulo',at('n3','são')))):
            if t<tt-.1: continue
            k=back((t-tt+.1)/.35); y=1080+i*190+60*(1-k); d.rounded_rectangle((60,y,W-60,y+164),32,fill=SUP); d.text((110,y+82),a,font=font(44),fill=AP,anchor='lm'); d.text((W-110,y+82),b,font=font(56,600),fill=FLO,anchor='rm')
        return im
    for i in (2,1,0):
        if i<=a: continue
        s=i-a; c=rs(C[i],960-60*s); cartao(im,c,(W-c.width)/2,420-46*s)
    if a>0:
        k=ease((t-tc[a]+.1)/.4)
        if k<1: cartao(im,C[a-1],60-1150*k,420)
    k=ease((t-tc[a]+.1)/.4); c=C[a].copy(); e=960/1088
    if t>=tv[a]-.1: l=Image.new('RGB',c.size,BR); kk=ease((t-tv[a]+.1)/.35); ImageDraw.Draw(l).rounded_rectangle((44*e,536*e,(44+276*kk)*e,612*e),10,fill=LIM); c=ImageChops.multiply(c,l)
    cartao(im,c,60,420); d=ImageDraw.Draw(im); d.text((W/2,1090+40*(1-k)),NM[a],font=font(50,600),fill=BR,anchor='mm')
    if t>=tv[a]-.1:
        v=VA[a]*ease((t-tv[a]+.1)/.6); d.text((W/2,1240),f'R$ {v:.1f} mi'.replace('.',',').replace(',0 mi',' mi'),font=font(140,700),fill=LIM,anchor='mm'); pill(im,W/2,1410,f'proposta até {PR[a]}',46,bg=SUP,k=back((t-tv[a]-.25)/.35))
    return im
def cD(t):
    im=fundo(); pill(im,W/2,190,'Antes de abrir o edital',44); e=960/1088; c=C[0].copy(); l=Image.new('RGB',c.size,BR); d=ImageDraw.Draw(l)
    for tt,(x0,y0,x1,y1) in zip(tk,((44,536,320,612),(690,444,1048,508),(908,536,1048,612))):
        if t>=tt-.1: k=ease((t-tt+.1)/.3); d.rounded_rectangle((x0*e,y0*e,(x0+(x1-x0)*k)*e,y1*e),10,fill=LIM)
    cartao(im,ImageChops.multiply(c,l),60,300+200*(1-ease((t-tD)/.4))); d=ImageDraw.Draw(im)
    for i,(a,b) in enumerate((('Valor','R$ 26,8 mi'),('Cidade','São Paulo/SP'),('Prazo','15/01'))):
        if t<tk[i]-.1: continue
        k=back((t-tk[i]+.1)/.35); y=960+i*180+60*(1-k); d.rounded_rectangle((60,y,W-60,y+156),32,fill=SUP); d.text((110,y+78),a,font=font(44),fill=AP,anchor='lm'); d.text((W-110,y+78),b,font=font(56,600),fill=FLO,anchor='rm')
    return im
def cE(t):
    im=fundo()
    if t<tDe-.15:
        k=io((t-tRe)/2.2); pill(im,W/2,190,'Resumo do edital',44); cartao(im,camera(AN2,lerp((66,580,1590),(66,780,1400),k),marcas=[(tRe+.1,r(34,304,212,328),.35),(tRe+.45,r(34,447,160,471),.35),(tRe+.8,r(34,518,160,542),.35)],t=t),60,280+300*(1-ease((t-tE)/.45))); return im
    o=AN1.copy(); d=ImageDraw.Draw(o)
    if t>=tPa: d.rounded_rectangle(r(184,262,326,313),38,outline=(90,200,60),width=14)
    if t>=tDs: d.rounded_rectangle(r(34,262,181,313),38,outline=AL,width=14)
    k=io((t-tDe)/.9); pill(im,W/2,190,'A decisão é sua',44); cartao(im,camera(o,lerp((66,570,1590),(66,570,1240),k)),60,280); return im
CEN=[(0,cA),(tB,cB),(tC,cC),(tD,cD),(tE,cE)]
ev=[('papel',.6,.9),('toque',1.15,.8),('papel',1.75,.8),('toque',tNd+.1,1),('ar',tB+.15,1),('papel',tLi,.9),('ar',tC+.15,1)]+[('papel',x,.9) for x in tc]+[('toque',at('n3','construtora'),.8),('toque',at('n3','são'),.8)]+list(zip(('nota','nota_mi','nota_sol'),tv,(1,1,1)))+[('ar',tD+.15,1)]+[('toque',x,1) for x in tk]+[('ar',tE+.15,1),('papel',tDe,1),('clique',tPa,1.2),('clique',tDs,1.2)]
if __name__=='__main__': print({k:round(v,2) for k,v in S.items()},round(P.T0,2)); render(P,CEN,ev,{},'Licit_NaLicit_Aberto_v2.mp4',[float(x) for x in sys.argv[1].split(',')] if len(sys.argv)>1 else None)
