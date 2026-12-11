# Telas de produto do pack 02 (1080x1920, fundo grafite, cartao claro). Uso: telas_produto.py lista|aviso saida.png [json]
import sys,json
from estatico import *
W,H=1080,1920
def fundo():
    im=Image.new('RGB',(W,H),GRAF); d=ImageDraw.Draw(im)
    for x in range(0,W,90): d.line((x,0,x,H),fill=(26,29,37),width=1)
    for y in range(0,H,90): d.line((0,y,W,y),fill=(26,29,37),width=1)
    return im,d
def sombra(im,box,r=36):
    x0,y0,x1,y1=box; sh=Image.new('RGBA',(W,H),(0,0,0,0)); ImageDraw.Draw(sh).rounded_rectangle((x0,y0+16,x1,y1+16),r,fill=(0,0,0,150)); im.paste(sh.filter(ImageFilter.GaussianBlur(18)),(0,0),sh.filter(ImageFilter.GaussianBlur(18)))
def lista(itens,out,n=3):
    im,d=fundo(); pilula(d,64,300,'profissiolicit.ai',font(34,600),GRAF,LIM)
    box=(64,400,W-64,400+300+n*250); sombra(im,box); d=ImageDraw.Draw(im); d.rounded_rectangle(box,36,fill=SUP)
    x=112; d.text((x,450),'Licitações para a sua empresa',font=font(44,600),fill=GRAF)
    d.text((x,525),'CNPJ',font=font(28),fill=AP); d.rounded_rectangle((x,565,W-112,645),16,fill=BR,outline=FLO,width=3)
    d.text((x+28,605),'12.345.678/0001-90',font=font(40),fill=GRAF,anchor='lm')
    y=690
    for i,c in enumerate(itens[:n]):
        d.rounded_rectangle((x,y,W-112,y+225),22,fill=BR,outline=(LIM if i==0 else (226,230,236)),width=(5 if i==0 else 2))
        d.text((x+30,y+28),c['cidade'],font=font(28),fill=AP); d.text((W-142,y+28),'PNCP',font=font(24,600),fill=(150,158,170),anchor='ra')
        fo=font(40,600); yy=y+72
        for l in quebra(d,c['objeto'],fo,W-112-x-60)[:2]: d.text((x+30,yy),l,font=fo,fill=FLO); yy+=50
        d.text((x+30,y+180),f"{c['valor']}  ·  até {c['fim']}",font=font(32,600),fill=GRAF)
        y+=250
    im.save(out)
def aviso(out):
    im,d=fundo(); pilula(d,64,300,'A Licit avisa',font(40,600),GRAF,LIM)
    b1=(64,420,W-64,800); sombra(im,b1); d=ImageDraw.Draw(im); d.rounded_rectangle(b1,36,fill=SUP)
    d.text((112,470),'Exigência do edital',font=font(34),fill=AP)
    d.text((112,525),'Certidão de regularidade',font=font(58,600),fill=FLO); d.text((112,595),'com o FGTS',font=font(58,600),fill=FLO)
    pilula(d,112,690,'Edital, p. 23',font(34,600),FLO,(220,240,212))
    b2=(64,860,W-64,1220); sombra(im,b2); d=ImageDraw.Draw(im); d.rounded_rectangle(b2,36,fill=SUP,outline=(214,98,48),width=5)
    d.text((112,910),'Documento da empresa',font=font(34),fill=AP)
    d.text((112,965),'Certidão do FGTS',font=font(58,600),fill=GRAF)
    d.text((112,1045),'Vence 28/01. Entrega 03/02.',font=font(38),fill=AP)
    pilula(d,112,1110,'Vence antes da entrega',font(34,600),BR,(214,98,48))
    im.save(out)
if __name__=='__main__':
    if sys.argv[1]=='lista': lista(json.load(open(sys.argv[3])),sys.argv[2])
    else: aviso(sys.argv[2])
