# Cartao de compra em tela cheia (1080x1920) para os videos do pack 02. Uso: cartao.py compra.json saida.png
import sys,json
from estatico import *
def cartao(c,out):
    W,H=1080,1920; im=Image.new('RGB',(W,H),GRAF); d=ImageDraw.Draw(im)
    for x in range(0,W,90): d.line((x,0,x,H),fill=(26,29,37),width=1)
    for y in range(0,H,90): d.line((0,y,W,y),fill=(26,29,37),width=1)
    st=logo('estrela-licit-branco.png',760); st.putalpha(st.split()[3].point(lambda p:p*0.07)); im.paste(st,(W-470,-260),st)
    y=360; pilula(d,64,y,'Aberta agora no PNCP',font(36,600),GRAF,LIM); y+=120
    cw=W-128; ch=640; card=Image.new('RGBA',(cw,ch),(0,0,0,0)); k=ImageDraw.Draw(card)
    k.rounded_rectangle((0,0,cw,ch),36,fill=SUP); k.text((48,44),c['cidade'],font=font(38,500),fill=AP)
    fo=font(54,600); yy=104
    for l in quebra(k,c['objeto'],fo,cw-96)[:3]: k.text((48,yy),l,font=fo,fill=FLO); yy+=66
    yy+=16; k.text((48,yy),'Valor estimado',font=font(30),fill=AP); yy+=42
    k.text((48,yy),c['valor'],font=font(108,600),fill=GRAF)
    pilula(k,48,ch-110,'Proposta até '+c['fim'],font(32,600),BR,FLO); k.text((cw-48,ch-50),'Fonte: PNCP',font=font(26),fill=(150,158,170),anchor='rs')
    sh=Image.new('RGBA',(cw+80,ch+80),(0,0,0,0)); ImageDraw.Draw(sh).rounded_rectangle((40,52,cw+40,ch+52),36,fill=(0,0,0,140)); sh=sh.filter(ImageFilter.GaussianBlur(18))
    im.paste(sh,(24,y-40),sh); im.paste(card,(64,y),card); im.save(out)
if __name__=='__main__': cartao(json.load(open(sys.argv[1])),sys.argv[2])
