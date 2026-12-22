#!/usr/bin/env python3
"""Cartela final limpa da serie: sobe por cima da cena a partir de T0 e segura ate o fim. uso: fecho.py entrada.mp4 saida.mp4 T0 FIM CORTE (a cena congela em CORTE)"""
import subprocess,sys
from PIL import Image,ImageDraw,ImageFont
e,o,T0,FIM,CORTE=sys.argv[1],sys.argv[2],*map(float,sys.argv[3:6]); W,H=1080,1920; R='../../../assets/'; n=round((FIM-T0)*30)
def F(s,w):
    f=ImageFont.truetype(R+'fonts/Sora-Variable.ttf',s); f.set_variation_by_axes([w]); return f
E=lambda x:1-(1-min(max(x,0),1))**3
L=Image.open(R+'marca/logos/licit-estrela-branco.png').convert('RGBA'); L=L.crop(L.getbbox()); L=L.resize((640,round(640*L.height/L.width)),Image.LANCZOS)
c=['ffmpeg','-nostdin'][:1]+['-v','error','-y','-i',e,'-f','rawvideo','-pix_fmt','rgba','-s',f'{W}x{H}','-r','30','-i','-','-filter_complex',f"[0:v]scale={W}:{H},trim=0:{CORTE},tpad=stop_mode=clone:stop_duration=8,trim=0:{FIM},setpts=PTS-STARTPTS[a];[1]setpts=PTS+{T0}/TB[b];[a][b]overlay=0:0:eof_action=repeat:format=auto,format=yuv420p[v]",'-map','[v]','-an','-c:v','libx264','-crf','17','-preset','fast','-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709',o]
p=subprocess.Popen(c,stdin=subprocess.PIPE)
for i in range(n):
    t=i/30; fr=Image.new('RGBA',(W,H),(0,0,0,0)); y=round(H*(1-E(t/.45)))
    card=Image.new('RGBA',(W,H),(36,61,50,255)); d=ImageDraw.Draw(card)
    def bota(im,y0,t1):
        k=E((t-t1)/.4)
        if k<=0: return
        a=im.copy(); a.putalpha(a.getchannel('A').point(lambda v:int(v*k))); card.alpha_composite(a,((W-im.width)//2,int(y0+50*(1-k))))
    def txt(s,tam,peso,cor,bg=None):
        f=F(tam,peso); w=int(f.getlength(s)); q=60 if bg else 6; im=Image.new('RGBA',(w+2*q,int(tam*1.9)),(0,0,0,0)); g=ImageDraw.Draw(im)
        if bg: g.rounded_rectangle((0,0,im.width-1,im.height-1),im.height//2,fill=bg)
        g.text((im.width/2,im.height/2),s,font=f,fill=cor,anchor='mm'); return im
    bota(L,690,.2); bota(txt('Toda a sua operação de licitações',42,400,(244,246,249)),905,.35)
    bota(txt('Teste grátis, sem cartão',62,600,(16,18,24),(168,242,122)),1070,.6); bota(txt('Para quem começa até 15/jan',44,500,(255,255,255)),1215,.8); bota(txt('profissiolicit.ai',50,600,(168,242,122)),1330,1.0)
    fr.paste(card,(0,y)); p.stdin.write(fr.tobytes())
p.stdin.close(); sys.exit(p.wait())
