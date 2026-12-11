# P2_03 secretario de obras: mestra e quadros iniciais
import subprocess,sys,os
from concurrent.futures import ThreadPoolExecutor
os.chdir(os.path.dirname(os.path.abspath(__file__)))
G='/home/user/licit-conteudo/scripts/gera_imagem.py'
CH=("CHARACTER: a 58-year-old Brazilian man of Italian-German descent from the south of Brazil, public works secretary of a small town. Fair, sun-weathered skin with freckles, short grey hair thinning at the crown, a neat grey moustache, light brown eyes, slightly heavy build. Short-sleeved checked shirt in blue and white, tucked into beige work trousers, a brown leather belt, a simple wristwatch, a pen in the shirt pocket. Expression: honest, a little worried, kind. ")
ST="STYLE: photorealistic cinematic still, 35mm look, shallow depth of field, soft natural light, muted realistic palette, fine film grain. A real person, no caricature. No readable text, no logos, no signage. "
PL=("PLACE: the yard of a small town hall in southern Brazil on a sunny morning: a simple two-storey municipal building with a flag pole, a parked yellow backhoe and a small municipal dump truck, piles of gravel and stacked concrete curbs, an unpaved street with red dirt beyond the gate, green hills in the distance. ")
V="Vertical 9:16 film still. SHOT: "
Q={'m':CH+ST+"Portrait: medium close-up of the man looking at the camera, plain light-grey background.",
'a':CH+ST+PL+V+"medium shot at eye level, he stands in the yard holding a rolled-up paper plan in one hand, looking at the camera with a worried, honest expression, mouth closed. The unpaved street and the backhoe are behind him.",
'b':CH+ST+PL+V+"medium close-up from a slightly different angle, he stands by the open gate with the unpaved red dirt street behind him, one hand on his hip, looking at the camera, mouth closed.",
'c':CH+ST+PL+V+"medium shot inside his simple office in the town hall: he sits at a wooden desk with an old monitor seen from the back and a pile of folders, a window to the yard behind him, looking at the camera, mouth closed.",
'd':CH+ST+PL+V+"close-up of his face and shoulders in the yard, soft backlight, looking straight into the camera with a sincere, almost pleading expression, mouth closed."}
def g(k,extra=[]):
    r=subprocess.run(['python3',G,'openai',Q[k],f'{k}.png','--tamanho','1024x1536','--qualidade','high']+extra,capture_output=True,text=True,timeout=600)
    return k,(r.stdout+r.stderr).strip().splitlines()[-1]
if __name__=='__main__':
    ks=sys.argv[1:] or list(Q)
    if 'm' in ks: print(g('m')); ks=[k for k in ks if k!='m']
    with ThreadPoolExecutor(4) as ex:
        for x in ex.map(lambda k:g(k,['--ref','m.png']),ks): print(x)
