import sys; sys.path.insert(0,'..'); from monta_comum import *
BG=cenario('b.png'); BG2=cenario('d.png')
def cartao(im,t,t0,y,h):
    y=y+300*(1-ease((t-t0)/0.35)); d=ImageDraw.Draw(im); d.rounded_rectangle((60,y,W-60,y+h),40,fill=SUP); return d,y
MSG=[('Pregoeira','Fornecedor 3, envie a proposta ajustada.','10:42',1),('Fornecedor 3','Enviada.','10:51',0),('Pregoeira','Recebida. Vou conferir.','10:53',1)]
def chat(im,t,at):
    im=BG(at('t3','durante'),t); tm=[at('t3','conversa')-.1,at('t3','sistema')-.1,at('t3','fica')-.1]; tl=at('t3','todo')-.1
    d,y=cartao(im,t,at('t3','durante'),330,cresce(t,(0,200),(tm[0],400),(tm[1],600),(tm[2],800),(tl,1090))); d.text((112,y+80),'Chat da sessão',font=font(54,600),fill=GRAF,anchor='lm'); d.text((112,y+144),'Exemplo',font=font(32),fill=AP,anchor='lm')
    te=at('t3','escrito')
    for i,(q,m,h,p) in enumerate(MSG):
        if t<tm[i]: continue
        k=back((t-tm[i])/.3); f=font(38); w=max(d.textlength(m,font=f),d.textlength(q,font=font(30,600))+170)+72; yy=y+200+i*200+40*(1-k); x=112 if p else W-112-w
        d.rounded_rectangle((x,yy,x+w,yy+172),30,fill=FLO if p else BR,outline=None if p else (214,219,227),width=3)
        d.text((x+36,yy+52),q,font=font(30,600),fill=LIM if p else AP,anchor='lm'); d.text((x+36,yy+114),m,font=f,fill=BR if p else GRAF,anchor='lm')
        if t>=te: d.rounded_rectangle((x+w-140,yy+28,x+w-28,yy+78),25,fill=LIM); d.text((x+w-84,yy+53),h,font=font(28,600),fill=GRAF,anchor='mm')
    if t>tl:
        d.line((112,y+830,W-112,y+830),fill=(214,219,227),width=3); d.text((112,y+884),'Quem está lendo',font=font(36,600),fill=GRAF,anchor='lm')
        for i in range(6):
            ta=tl+.12*i
            if t<ta: continue
            r=54*back((t-ta)/.3); cx=170+i*148; cy=y+990; d.ellipse((cx-r,cy-r,cx+r,cy+r),fill=LIM); r>45 and d.text((cx,cy),f'F{i+1}',font=font(38,600),fill=GRAF,anchor='mm')
    return im
def calend(im,t,at):
    im=BG(at('t4','dúvida'),t); d,y=cartao(im,t,at('t4','dúvida'),360,cresce(t,(0,720),(at('t4','três')+.84,980))); d.text((112,y+84),'Dúvida sobre o edital',font=font(54,600),fill=GRAF,anchor='lm')
    cw=(W-224)/7; t3=at('t4','três')
    for i,s in enumerate('STQQSSD'): d.text((112+cw*(i+.5),y+180),s,font=font(36,600),fill=AP,anchor='mm')
    for n in range(11,25):
        l,c=divmod(n-11,7); cx=112+cw*(c+.5); cy=y+300+l*210; b=(cx-cw/2+6,cy-92,cx+cw/2-6,cy+92); fds=c>4
        bg,fg=(232,235,240) if fds else BR,(176,183,194) if fds else GRAF; sub=None
        if n==20: bg,fg=GRAF,BR
        for j,dd in enumerate((19,18,15)):
            if n==dd and t>=t3+.28*j: bg=LIM; sub=str(j+1)
        d.rounded_rectangle(b,20,fill=bg); d.text((cx,cy-22 if (sub or n==20) else cy),str(n),font=font(46,600),fill=fg,anchor='mm')
        if n==20: d.text((cx,cy+42),'sessão',font=font(28,600),fill=LIM,anchor='mm')
        if sub: d.text((cx,cy+42),sub,font=font(36,600),fill=FLO,anchor='mm')
    if t>=t3+.84:
        k=ease((t-t3-.84)/.3); cx=112+cw*4.5; cy=y+300; g=8; d.rounded_rectangle((cx-cw/2-g+6,cy-92-g,cx+cw/2+g-6,cy+92+g),26,outline=FLO,width=8)
        yy=y+640+50*(1-k); d.rounded_rectangle((112,yy,W-112,yy+190),28,fill=FLO); d.text((150,yy+66),'Último dia para perguntar',font=font(36),fill=BR,anchor='lm'); d.text((150,yy+130),'sexta, dia 15',font=font(56,600),fill=LIM,anchor='lm')
    d.text((112,y+cresce(t,(0,660),(t3+.84,924))),'Lei 14.133, art. 164. Datas de exemplo.',font=font(32),fill=AP,anchor='lm')
    return im
def licit(im,t,at):
    im=BG2(at('t6','na'),t); tr=at('t6','resposta')-.1; tp=at('t6','página')-.1; d=ImageDraw.Draw(im); pill(d,W/2,230,'profissiolicit.ai',font(44,600)); d,y=cartao(im,t,at('t6','na'),360,cresce(t,(0,370),(tr,930))); d.text((112,y+84),'Pergunte ao edital',font=font(54,600),fill=GRAF,anchor='lm'); d.text((112,y+148),'Edital de exemplo',font=font(32),fill=AP,anchor='lm')
    q='Quais certidões o edital pede?'; a=at('t6','você'); b=at('t6','edital',True); n=int(len(q)*cl((t-a)/(b-a)))
    f=font(42,500)
    if n: w=d.textlength(q,font=f)+76; x=W-112-w; d.rounded_rectangle((x,y+210,W-112,y+320),34,fill=FLO); d.text((x+38,y+265),q[:n],font=f,fill=BR,anchor='lm')
    if t>=tr:
        yy=y+370+60*(1-back((t-tr)/.35)); d.rounded_rectangle((112,yy,W-170,yy+500),34,fill=BR,outline=(214,219,227),width=3)
        for i,s in enumerate(('Fazenda federal','FGTS','Débitos trabalhistas')):
            if t>=tr+.12*i: d.ellipse((156,yy+76+i*96-12,180,yy+76+i*96+12),fill=FLO); d.text((210,yy+76+i*96),s,font=font(44,600),fill=GRAF,anchor='lm')
        if t>=tp:
            k=back((t-tp)/.3); f=font(50,600); w=d.textlength('página 12',font=f)+84; d.rounded_rectangle((156,yy+360,156+w*k,yy+454),47,fill=LIM); k>.8 and d.text((156+w/2,yy+407),'página 12',font=f,fill=GRAF,anchor='mm')
    return im
S=[dict(k='e1',v='e1',pre=.55),dict(k='e2',v='e2',zoom=(1.1,.5,.2)),dict(k='t3',tela=chat),dict(k='t4',tela=calend),dict(k='e5',v='e5',pos=.5),dict(k='t6',tela=licit),dict(k='e7',v='e7',pos=1.05)]
ev=lambda at,s,T0:[('ar',s('t3')+.15,1),('toque',at('t3','conversa'),.8),('toque',at('t3','sistema'),.8),('toque',at('t3','fica'),.8),('papel',s('t4')+.2,1),('toque',at('t4','três'),.8),('nota',at('t4','três')+.9,.8),('ar',s('t6')+.15,1),('teclas',at('t6','você'),.8),('papel',at('t6','resposta'),.8),('nota_mi',at('t6','página'),.8)]
FX={'Proficio':'Profissio','Profício':'Profissio','Licite':'Licit','Liciti':'Licit','Licit,':'Licit,'}
if __name__=='__main__': monta(S,sys.argv[1] if len(sys.argv)>1 else 'Licit_DonaNorma06_NaoAdiantaMeLigar_v1.mp4',ev,FX,{'todos','chat','antes','doze','página'},ritmo=1.15)
