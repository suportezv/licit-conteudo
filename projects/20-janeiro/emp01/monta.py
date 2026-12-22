import sys; sys.path.insert(0,'..'); from monta_comum import *
CNPJ='12.345.678/0001-90'
LST=[('Prefeitura de Vera Cruz/SP','Instalação e manutenção de ar-condicionado','R$ 570.892','até 26/01'),('Câmara de Barra do Garças/MT','Instalação e manutenção de ar-condicionado','R$ 204.984','até 14/01'),('Prefeitura de Limeira/SP','Manutenção de ar-condicionado','R$ 1.293.700','até 19/02')]
def quebra(d,s,f,w):
    L=['']
    for p in s.split():
        if d.textlength((L[-1]+' '+p).strip(),font=f)<=w: L[-1]=(L[-1]+' '+p).strip()
        else: L.append(p)
    return L
def lista(im,t,at):
    d=ImageDraw.Draw(im); pill(d,W/2,230,'profissiolicit.ai',font(44,600)); t0=at('h6','agora'); y=340+300*(1-ease((t-t0)/0.35)); a=at('h6','cnpj')-0.35; b=at('h6','cnpj',True); tv=at('h6','cnpj',True)+0.3
    d.rounded_rectangle((60,y,W-60,y+1130),40,fill=SUP); d.text((112,y+76),'Licitações para sua empresa',font=font(48,600),fill=GRAF,anchor='lm')
    d.rounded_rectangle((112,y+130,W-112,y+230),20,fill=BR,outline=FLO,width=4); n=int(len(CNPJ)*cl((t-a)/(b-a))); d.text((146,y+180),CNPJ[:n]+('|' if n<len(CNPJ) and int(t*4)%2 else ''),font=font(44),fill=GRAF,anchor='lm')
    for i,(o,ob,v,e) in enumerate(LST):
        ta=tv-0.1+0.22*i
        if t<ta: continue
        yy=y+266+i*280+50*(1-back((t-ta)/0.35)); d.rounded_rectangle((112,yy,W-112,yy+258),22,fill=BR,outline=(220,224,230),width=2); d.text((146,yy+44),o,font=font(30),fill=AP,anchor='lm')
        f=font(38,600)
        for j,l in enumerate(quebra(d,ob,f,W-300)[:2]): d.text((146,yy+96+j*48),l,font=f,fill=GRAF,anchor='lm')
        d.text((146,yy+212),f'{v}  ·  {e}',font=font(36,600),fill=FLO,anchor='lm')
    return im
def movel(im,t,at):
    ta=at('h8','ver')+0.75
    if t<ta: return im
    im=im.copy(); d=ImageDraw.Draw(im); y=1270+90*(1-back((t-ta)/0.35)); d.rounded_rectangle((60,y,W-60,y+330),40,fill=SUP); d.text((112,y+62),'Prefeitura de Jequitibá/MG',font=font(34),fill=AP,anchor='lm'); d.text((112,y+132),'Móveis planejados',font=font(58,600),fill=GRAF,anchor='lm'); d.text((112,y+200),'R$ 78.999  ·  até 12/01',font=font(40,600),fill=FLO,anchor='lm')
    if t>ta+.45: q=back((t-ta-.45)/.3); f=font(34,600); s='Só micro e pequena empresa'; w=d.textlength(s,font=f)+52; d.rounded_rectangle((112,y+240,112+w*q,y+300),30,fill=LIM); q>.8 and d.text((138,y+270),s,font=f,fill=GRAF,anchor='lm')
    return im
S=[dict(k='h1',v='h1',pre=.25,pos=.1),dict(k='w2',v='w2',pos=.12),dict(k='h3',v='h3',pos=.35),dict(k='w4',v='w4',pos=.12),dict(k='h5',v='h5',zoom=(1.16,.25,.1),pos=.2),dict(k='h6',tela=lista),dict(k='w7',v='w7',zoom=(1.12,.8,.15),pos=.15),dict(k='h8',v='h8',tela=movel,pos=3.1)]
ev=lambda at,s,T0:[('ar',s('h6')+.15,1),('teclas',at('h6','cnpj')-.35,1),('papel',at('h6','cnpj',True)+.35,1),('toque',at('h6','cnpj',True)+.75,.7),('nota',at('h8','ver')+.8,.9),('toque',at('h8','ver')+1.25,.7)]
if __name__=='__main__': monta(S,'Licit_Empresarios01_EuSoSabiaDepois_v2.mp4',ev,{'Proficio':'Profissio','Profício':'Profissio','Licite':'Licit','que':'que'},{'depois','concorrente','avisa','semanas','marcenaria'},0.08)
