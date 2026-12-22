#!/usr/bin/env python3
"""Capas de reel da Licit (1080x1920 JPG). Tudo que importa fica no miolo 3:4 (y 240 a 1680), que e o que o grid mostra;
o contador de visualizacoes cobre o canto inferior esquerdo (y > 1540) e o icone de reel o superior direito.
uso: capa.py [chave ...]   ->  out/<data>_<chave>.jpg   e   out/grid.png (previa do perfil)"""
import json,sys,os
from PIL import Image,ImageDraw,ImageFont,ImageFilter
R='/home/user/licit-conteudo/'; W,H=1080,1920; GRA=(16,18,24); FLO=(36,61,50); LIM=(168,242,122); BR=(255,255,255)
def font(s,w=600):
    f=ImageFont.truetype(R+'assets/fonts/Sora-Variable.ttf',s); f.set_variation_by_axes([w]); return f
def fundo(c):
    if c.get('foto'):
        a=Image.open(c['foto'] if '/' in c['foto'] else f"fotos/{c['foto']}.png").convert('RGB'); z=c.get('zoom',1.0); k=max(W/a.width,H/a.height)*z
        a=a.resize((round(a.width*k),round(a.height*k)),Image.LANCZOS); fx,fy=c.get('foco',(.5,.5)); x=round((a.width-W)*fx); y=round((a.height-H)*fy); im=a.crop((x,y,x+W,y+H)); dy=c.get('dy',0)
        if dy>0:   # desce a foto; o topo e espelhado e desfocado com emenda suave
            n=Image.new('RGB',(W,H)); n.paste(im,(0,dy)); n.paste(im.crop((0,0,W,dy)).transpose(Image.FLIP_TOP_BOTTOM),(0,0))
            m=Image.new('L',(1,H)); m.putdata([int(255*min(max((dy+40-y)/160,0),1)) for y in range(H)]); im=Image.composite(n.filter(ImageFilter.GaussianBlur(24)),n,m.resize((W,H)))
        if dy<0: n=Image.new('RGB',(W,H),GRA); n.paste(im,(0,dy)); im=n
        m=Image.new('L',(1,H)); ini=c.get('grad',860)
        m.putdata([int(max(min(max((y-ini)/420,0),1)**1.1*238, max(0,(470-y)/470)*110)) for y in range(H)]); im.paste(Image.new('RGB',(W,H),GRA),(0,0),m.resize((W,H))); return im
    im=Image.new('RGB',(W,H),c['cor']); esc=c['cor']==GRA or c['cor']==FLO
    s=Image.open(R+f"assets/marca/logos/estrela-licit-{'branco' if esc else 'floresta'}.png").convert('RGBA'); s=s.crop(s.getbbox()); s=s.resize((1150,round(1150*s.height/s.width)),Image.LANCZOS)
    s.putalpha(s.getchannel('A').point(lambda v:int(v*(.10 if esc else .13)))); im.paste(s,(430,190),s); return im
def capa(k,c):
    im=fundo(c); d=ImageDraw.Draw(im); claro=not c.get('foto') and c['cor']==LIM; tx=GRA if claro else BR; bg,fg=((GRA,LIM) if claro else (LIM,GRA))
    # serie, no alto a esquerda
    f=font(34); t=c['serie']; w=d.textlength(t,font=f); d.rounded_rectangle((64,292,64+w+56,362),35,fill=GRA if not claro else FLO); d.text((92,327),t,font=f,fill=BR,anchor='lm')
    if c.get('num'):   # numero gigante (ofertas)
        f=font(c.get('numt',620),700); d.text((60,c.get('numy',720)),c['num'],font=f,fill=tx,anchor='lm')
    # titulo: *trecho* vira pilula; ancorado embaixo
    L=c['titulo'].split('\n'); s=c.get('tam',118)
    while max(font(s).getlength(l.replace('*',''))+(60 if '*' in l else 0) for l in L)>W-128: s-=2
    f=font(s); lh=round(s*1.2); y=c.get('base',1500)-lh*len(L)
    for l in L:
        x=64
        for i,p in enumerate(l.split('*')):
            if not p: continue
            w=f.getlength(p)
            if i%2: d.rounded_rectangle((x-2,y+lh*.04,x+w+48,y+lh*1.02),26,fill=bg); d.text((x+23,y+lh*.53),p,font=f,fill=fg,anchor='lm'); x+=w+58
            else: d.text((x,y+lh*.53),p,font=f,fill=tx,anchor='lm'); x+=w
        y+=lh+ (10 if '*' in l else 0)
    lg=Image.open(R+f"assets/marca/logos/licit-estrela-{'floresta' if claro else 'branco'}.png").convert('RGBA'); lg=lg.crop(lg.getbbox()); lg=lg.resize((round(58*lg.width/lg.height),58),Image.LANCZOS); im.paste(lg,(W-64-lg.width,1572),lg)
    o=f"out/{c['data']}_{k}.jpg"; im.save(o,quality=93); return o
if __name__=='__main__':
    C=json.load(open('capas.json')); [c.update(cor={'lima':LIM,'floresta':FLO,'grafite':GRA}[c['cor']]) for c in C.values() if 'cor' in c]
    os.makedirs('out',exist_ok=True)
    for k in sys.argv[1:] or C: print(capa(k,C[k]))
    ks=sorted(C,key=lambda k:(C[k]['data'],C[k].get('ord',0)),reverse=True); g=Image.new('RGB',(5*310,4*413))
    for i,k in enumerate(ks[:20]):
        p=f"out/{C[k]['data']}_{k}.jpg"
        if os.path.exists(p): g.paste(Image.open(p).crop((0,240,1080,1680)).resize((306,408),Image.LANCZOS),(i%5*310,i//5*413))
    g.save('out/grid.png')
