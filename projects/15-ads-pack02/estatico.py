# P2_06: cartao estatico de licitacao aberta (9:16 e 4:5). Uso: estatico.py compras.json saida_dir
import sys,json,os
from PIL import Image, ImageDraw, ImageFont, ImageFilter
R='/home/user/licit-conteudo/'; F=R+'assets/fonts/Sora-Variable.ttf'
GRAF=(16,18,24); FLO=(36,61,50); LIM=(168,242,122); BR=(255,255,255); AP=(89,97,110); SUP=(244,246,249)
def font(s,w=500):
    f=ImageFont.truetype(F,s)
    try: f.set_variation_by_axes([w])
    except Exception: pass
    return f
def logo(nome,larg):
    L=Image.open(R+'assets/marca/logos/'+nome).convert('RGBA'); L=L.crop(L.getbbox())
    return L.resize((larg,int(L.height*larg/L.width)),Image.LANCZOS)
def quebra(d,txt,f,larg):
    out=[];lin=''
    for w in txt.split():
        t=(lin+' '+w).strip()
        if d.textlength(t,font=f)<=larg: lin=t
        else: out.append(lin); lin=w
    return out+[lin]
def pilula(d,x,y,txt,f,fg,bg,pad=(30,16)):
    w=d.textlength(txt,font=f); h=f.size
    d.rounded_rectangle((x,y,x+w+2*pad[0],y+h+2*pad[1]),(h+2*pad[1])//2,fill=bg); d.text((x+pad[0],y+pad[1]+h*0.08),txt,font=f,fill=fg)
    return x+w+2*pad[0]
def peca(c,W,H,out):
    v=H>1600; s=1.0
    im=Image.new('RGB',(W,H),FLO); d=ImageDraw.Draw(im)
    for x in range(0,W,90): d.line((x,0,x,H),fill=(48,76,63),width=1)
    for y in range(0,H,90): d.line((0,y,W,y),fill=(48,76,63),width=1)
    st=logo('estrela-licit-branco.png',760); a=st.split()[3].point(lambda p:p*0.10); st.putalpha(a)
    im.paste(st,(W-470,-260 if v else -330),st)                     # estrela sangrando no canto, reta
    lg=logo('licit-estrela-branco.png',230); im.paste(lg,(64,64),lg)
    y=290 if v else 190
    fh=font(92 if v else 84,600)
    for l in ['Sua empresa','viu essa?']:
        d.text((64,y),l,font=fh,fill=BR); y+=int(fh.size*1.08)
    y+=28 if v else 22
    pilula(d,64,y,'Aberta agora no PNCP',font(34 if v else 32,600),GRAF,LIM); y+=104 if v else 100
    cw=W-128; ch=560
    card=Image.new('RGBA',(cw,ch),(0,0,0,0)); k=ImageDraw.Draw(card)
    k.rounded_rectangle((0,0,cw,ch),36,fill=SUP)
    k.text((48,40),c['cidade'],font=font(34,500),fill=AP)
    fo=font(50,600); yy=92
    for l in quebra(k,c['objeto'],fo,cw-96)[:3]: k.text((48,yy),l,font=fo,fill=FLO); yy+=int(fo.size*1.22)
    yy+=14; k.text((48,yy),'Valor estimado',font=font(28),fill=AP); yy+=38
    fv=font(100,600); k.text((48,yy),c['valor'],font=fv,fill=GRAF)
    pilula(k,48,ch-104,'Proposta até '+c['fim'],font(30,600),BR,FLO)
    k.text((cw-48,ch-46),'Fonte: PNCP',font=font(24),fill=(150,158,170),anchor='rs')
    sh=Image.new('RGBA',(cw+80,ch+80),(0,0,0,0)); ImageDraw.Draw(sh).rounded_rectangle((40,52,cw+40,ch+52),36,fill=(0,0,0,120)); sh=sh.filter(ImageFilter.GaussianBlur(18))
    im.paste(sh,(64-40,y-40),sh); im.paste(card,(64,y),card); y+=ch+(34 if v else 30)
    fc=font(36); ph='CNPJ da sua empresa'; fh2=104 if v else 100
    d.rounded_rectangle((64,y,W-64,y+fh2),24,fill=BR)
    d.text((100,y+fh2/2),ph,font=fc,fill=(150,158,170),anchor='lm'); cx=100+d.textlength(ph,font=fc)+10; d.line((cx,y+26,cx,y+fh2-26),fill=FLO,width=4)
    bw=280; d.rounded_rectangle((W-64-bw-12,y+12,W-76,y+fh2-12),18,fill=LIM); d.text((W-76-bw/2-6,y+fh2/2),'Ver grátis',font=font(34,600),fill=GRAF,anchor='mm')
    y+=fh2+(34 if v else 30)
    if v:
        d.text((64,y),'Outras abertas para o seu CNPJ',font=font(30,600),fill=LIM); y+=56
        for i,(ob,vl) in enumerate([('Reforma de unidade escolar','R$ 6██.███'),('Pavimentação de vias urbanas','R$ 2.█ mi')]):
            it=Image.new('RGBA',(W-128,150),(0,0,0,0)); q=ImageDraw.Draw(it); q.rounded_rectangle((0,0,W-128,150),26,fill=(244,246,249,235))
            q.text((40,30),ob,font=font(38,600),fill=FLO); q.text((40,88),vl+'  ·  prazo em janeiro',font=font(30),fill=AP)
            it=it.filter(ImageFilter.GaussianBlur(7)); im.paste(it,(64,y),it); y+=168
        cad=font(40,600); d.rounded_rectangle((W/2-60,y-250,W/2+60,y-130),26,fill=GRAF)
        d.rounded_rectangle((W/2-28,y-210,W/2+28,y-162),8,outline=LIM,width=6); d.arc((W/2-22,y-236,W/2+22,y-196),180,360,fill=LIM,width=6)
        d.text((64,H-110),'profissiolicit.ai',font=font(36,600),fill=LIM)
    else:
        fl=font(33,500); d.text((64,y),'Digite o CNPJ e veja as abertas para a sua empresa.',font=fl,fill=BR)
        d.text((64,H-52),'profissiolicit.ai',font=font(32,600),fill=LIM,anchor='ls')
    im.save(out,quality=95)
if __name__=='__main__':
    C=json.load(open(sys.argv[1])); od=sys.argv[2]; os.makedirs(od,exist_ok=True)
    for c in C:
        peca(c,1080,1920,f"{od}/P2_06_{c['id']}_9x16.png"); peca(c,1080,1350,f"{od}/P2_06_{c['id']}_4x5.png")
        print(c['id'])
