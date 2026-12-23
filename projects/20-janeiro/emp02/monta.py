import sys; sys.path.insert(0,'..'); from monta_comum import *
CNPJ='12.345.678/0001-90'
BG=cenario('b.png')
def lista(im,t,at):
    im=BG(at('f4','eu'),t); t0=at('f4','olha'); tp=at('f4','pintar')-.1; tg=at('f4','três')-.1; tv=at('f4','r$')-.05; b=at('f4','empresa',True); d=ImageDraw.Draw(im); pill(d,W/2,230,'profissiolicit.ai',font(44,600)); y=340+300*(1-ease((t-at('f4','eu'))/.35)); a=at('f4','cnpj')-.35; X0=b+.15; hh=cresce(t,(0,280),(X0,640),(tg,725),(tv,1055))
    d.rounded_rectangle((60,y,W-60,y+hh),40,fill=SUP); d.text((112,y+76),'Licitações para sua empresa',font=font(48,600),fill=GRAF,anchor='lm')
    d.rounded_rectangle((112,y+130,W-112,y+230),20,fill=BR,outline=FLO,width=4); n=int(len(CNPJ)*cl((t-a)/(b-a))); d.text((146,y+180),CNPJ[:n]+('|' if n<len(CNPJ) and int(t*4)%2 else ''),font=font(44),fill=GRAF,anchor='lm')
    if t<b+.15: return im
    yy=y+270+60*(1-back((t-b-.15)/.35)); fim=max(yy+62,y+hh-50); d.rounded_rectangle((112,yy,W-112,fim),30,fill=BR,outline=(214,219,227),width=3)
    if t<t0+.2:
        for i,w in enumerate((420,640,520)): yy+130+i*84<fim and d.rounded_rectangle((156,yy+70+i*84,156+w,yy+106+i*84),18,fill=(226,230,236))
    if t>=t0+.2: d.text((156,yy+72),'Aberta agora',font=font(36,600),fill=AL,anchor='lm')
    if t>=t0+.2: [d.text((156,yy+160+j*74),l,font=font(58,600),fill=GRAF,anchor='lm') for j,l in enumerate(('Reforma e pintura','da quadra do ginásio')) if t>=tp+.12*j]
    if t>=tg: d.text((156,yy+330),'Prefeitura de Três Coroas/RS',font=font(40),fill=AP,anchor='lm')
    if t>=tv: k=ease((t-tv)/.6); d.rounded_rectangle((156,yy+400,W-156,yy+570),28,fill=LIM); d.text((196,yy+485),'R$ '+f'{int(230906*k):,}'.replace(',','.'),font=font(92,600),fill=GRAF,anchor='lm')
    if t>=tv+.5: d.text((156,yy+660),'Proposta até 25/01, 13h',font=font(44,600),fill=FLO,anchor='lm')
    return im
def folha(im,t,k,titulo,rot,lin,tem):
    """cartao baixo sobre o clipe; cada linha entra na palavra"""
    if t<tem[0]: return im
    d=ImageDraw.Draw(im); h=110+94*len(lin); y=1410-h+120*(1-ease((t-tem[0])/.3)); d.rounded_rectangle((60,y,W-60,y+h),36,fill=SUP); d.text((108,y+58),titulo,font=font(36,600),fill=AP,anchor='lm')
    for i,((a,b),ta) in enumerate(zip(lin,tem)):
        if t<ta: continue
        yy=y+140+i*94; d.text((108,yy),a,font=font(38),fill=GRAF,anchor='lm'); f=font(42,600); w=d.textlength(b,font=f)+52; q=back((t-ta)/.3); d.rounded_rectangle((W-108-w*q,yy-38,W-108,yy+38),38,fill=LIM); q>.8 and d.text((W-108-w/2,yy),b,font=f,fill=GRAF,anchor='mm')
    return im
def edital(im,t,at): return folha(im,t,'f5','Edital do ginásio, Três Coroas/RS',0,[('Obra','pintura da quadra'),('Prazo','até 25/01'),('Vence','menor preço')],[at('f5','pedem')-.1,at('f5','quando')-.1,at('f5','escolhem')-.1])
def result(im,t,at): return folha(im,t,'f7','Etapa 1 do mesmo ginásio, no PNCP',0,[('Quem ganhou','nome e CNPJ'),('Fechou em','R$ 478.000')],[at('f7','nome')-.1,at('f7','valor')-.1])
S=[dict(k='p1',v='p1',pre=.25,pos=.12),dict(k='f2',v='f2',pos=.12),dict(k='p3',v='p3',pos=.25),dict(k='f4',tela=lista,pos=.7),dict(k='f5',v='f5',tela=edital,pos=.5),dict(k='p6',v='p6',pos=.15),dict(k='f7',v='f7',tela=result,zoom=(1.14,.55,.2),pos=.55),dict(k='p8',v='p8',zoom=(1.18,.25,.45),pre=.5,pos=.4)]
ev=lambda at,s,T0:[('ar',s('f4')+.15,1),('teclas',at('f4','cnpj')-.35,1),('papel',at('f4','empresa',True)+.2,.9),('nota',at('f4','três',True)+.9,.8),('toque',at('f5','pedem'),.8),('toque',at('f5','quando'),.8),('toque',at('f5','escolhem'),.8),('toque',at('f7','nome'),.8),('nota_mi',at('f7','valor'),.8)]
FX={'Proficio':'Profissio','Profício':'Profissio','Licite':'Licit','Liciti':'Licit','Digite':'Digita'}
if __name__=='__main__': monta(S,sys.argv[1] if len(sys.argv)>1 else 'Licit_Empresarios02_MeuPaiNaoAcreditava_v1.mp4',ev,FX,{'dono','edital','r$ 230 mil','escrito','valor'},0.08)
