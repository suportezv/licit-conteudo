# Carrossel "Vale a pena disputar?" (12/01, 18h): seis perguntas, cada uma com o recorte real do resumo do edital na Licit.
import os,sys; os.chdir(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0,'..'); from base import *
import base as B
W,H=1080,1350; q=3.527; L=lambda n:Image.open(f'../aberto/telas/{n}.png').convert('RGB'); A2,A3=L('h_an2'),L('h_an3')
def f(bg): im=Image.new('RGB',(W,H),bg); im.paste(B.grade.crop((0,0,W,H)),(0,0),B.grade.crop((0,0,W,H))); return im
def pag(d,i,c): d.text((W-80,96),f'{i}/8',font=font(34,600),fill=c,anchor='rm')
def rec(im,y0,y1,src,y,x1=451):
    c=src.crop(tuple(int(v*q) for v in (26,y0,x1,y1))); w=920; c=c.resize((w,int(c.height*w/c.width)),Image.LANCZOS); c.paste((255,255,255),(0,0,w,5)); c.paste((255,255,255),(0,c.height-5,w,c.height)); cartao(im,c,80,y,28); return y+c.height
logo=Image.open([p for p in ('../../../remotion/public/logo-produto-branco.png','x') if os.path.exists(p)][0]).convert('RGBA') if os.path.exists('../../../remotion/public/logo-produto-branco.png') else None
Q=[('Dá tempo?','Conte os dias até a entrega e veja se sobra prazo para juntar documento, visitar e montar o preço.',A2,280,343,396),
('É perto?','Distância vira frete, diária e hora de equipe. Entra na conta antes do lance.',A2,423,486,240),
('Cabe no seu caixa?','Você executa primeiro e recebe depois. O valor precisa caber no seu fôlego.',A2,494,557,240),
('Tem visita?','Obrigatória, você precisa ir. Facultativa, vale ir mesmo assim se o preço depende do local.',A3,350,413,240),
('Pede garantia?','A da proposta é antes da disputa. A do contrato só entra se você vencer.',A3,421,484,425),
('Você tem o atestado?','Compare a quantidade mínima do edital com a que você já executou. Sem ele, o menor preço não basta.',A3,564,720,451)]
# capa
im,_=None,None; p=Image.open('../fotos/disputar.png').convert('RGB'); e=W/p.width; p=p.resize((W,int(p.height*e)),Image.LANCZOS).crop((0,60,W,60+H)); g=Image.new('L',(1,H)); g.putdata([int(max(cl((300-y)/300)*140,cl((y-600)/420)*240)) for y in range(H)]); p.paste(Image.new('RGB',(W,H),GRAF),(0,0),g.resize((W,H)))
pill(p,300,100,'Antes de disputar',40); d=ImageDraw.Draw(p); pag(d,1,BR); d.text((80,960),'Vale a pena',font=font(112,600),fill=BR,anchor='lm'); w=d.textlength('disputar?',font=font(112,600)); d.rounded_rectangle((80,1026,80+w+64,1166),40,fill=LIM); d.text((112,1094),'disputar?',font=font(112,600),fill=GRAF,anchor='lm'); d.text((80,1240),'Seis perguntas, num edital de verdade',font=font(40),fill=BR,anchor='lm'); d.text((W-80,1240),'→',font=font(60,600),fill=LIM,anchor='rm') if 0 else None; p.save('out/disputar-01.png')
def quebra(d,t,fo,w):
    o=['']
    for x in t.split():
        if d.textlength((o[-1]+' '+x).strip(),font=fo)>w: o.append('')
        o[-1]=(o[-1]+' '+x).strip()
    return o
for i,(a,b,src,y0,y1,x1) in enumerate(Q):
    im=f(FLO if i%2==0 else GRAF); d=ImageDraw.Draw(im); d.text((W+30,-70),str(i+1),font=font(640,700),fill=(50,80,66) if i%2==0 else (32,36,46),anchor='ra'); pag(d,i+2,BR)
    d.text((80,330),'Pergunta '+str(i+1),font=font(38,600),fill=LIM,anchor='lm'); fo=font(100 if len(a)<17 else 82,600); y=440
    for l in quebra(d,a,fo,920): d.text((80,y),l,font=fo,fill=BR,anchor='lm'); y+=112
    y+=10
    for l in quebra(d,b,font(44),900): d.text((80,y),l,font=font(44),fill=(214,222,218),anchor='lm'); y+=62
    y=max(y+50,860); d.text((80,y),'No resumo da Licit',font=font(34,600),fill=LIM,anchor='lm'); rec(im,y0,y1,src,y+44,x1); im.save(f'out/disputar-{i+2:02d}.png')
im=f(LIM); d=ImageDraw.Draw(im); pag(d,8,FLO); y=300
for l in ('Seis respostas','num resumo só.','Aí você decide.'): d.text((80,y),l,font=font(98,600),fill=GRAF,anchor='lm'); y+=122
c=L('h_an1').crop(tuple(int(v*q) for v in (20,164,451,201))); c2=L('h_an1').crop(tuple(int(v*q) for v in (20,256,451,324))); w=920; k=w/c.width; o=Image.new('RGB',(w,int((c.height+c2.height)*k))); o.paste(c.resize((w,int(c.height*k)),Image.LANCZOS),(0,0)); o.paste(c2.resize((w,o.height-int(c.height*k)),Image.LANCZOS),(0,int(c.height*k))); cartao(im,o,80,720,28)
d.text((80,1080),'Teste a Licit com um edital seu.',font=font(46,600),fill=GRAF,anchor='lm'); d.text((80,1146),'Grátis e sem cartão, para começar até 15/jan.',font=font(42),fill=FLO,anchor='lm'); im.save('out/disputar-08.png')
