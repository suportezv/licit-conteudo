# P2_04 Socios no canteiro: quadros iniciais (gpt-image, mestras do Rafael e do Jorge como anexo)
import subprocess,sys,os
from concurrent.futures import ThreadPoolExecutor
os.chdir(os.path.dirname(os.path.abspath(__file__)))
G='/home/user/licit-conteudo/scripts/gera_imagem.py'; D='/home/user/licit-conteudo/projects/10-ads-dezembro/'
P=("Attachment 1 is Rafael: a 31-year-old Brazilian man, medium brown skin, short dark curly hair with low fade, short beard, round thin black metal glasses. Here he wears a white hard hat, a charcoal-grey sweatshirt with sleeves pushed up and a high-visibility orange vest. "
   "Attachment 2 is Jorge: a 62-year-old Brazilian man, dark brown skin, short grey hair, thick grey moustache. Here he wears a yellow hard hat, a light-blue short-sleeved button shirt with folded reading glasses in the chest pocket, a high-visibility orange vest, dark trousers, steel watch. "
   "Keep EXACTLY the same two men and faces. When a third attachment is given, it shows the same construction site: keep the same place and light. ")
O=("PLACE: a public school construction site in a small Brazilian town on a sunny late morning: the concrete frame and steel roof trusses of a covered sports court under construction behind them, scaffolding, a pile of bricks, a small cement mixer, a red dirt ground, a simple school building in the background. ")
S="Vertical 9:16 cinematic film still, photorealistic, 35mm look, shallow depth of field, fine grain. No readable text, no logos, no captions. SHOT: "
Q={'a':"medium two-shot at eye level: Rafael in front, holding a smartphone in one hand and looking at it with raised eyebrows, impressed; Jorge stands half a step behind at his side, arms crossed, skeptical, looking at Rafael. Both mouths closed. The court structure is behind them.",
'b':"medium close-up single of Jorge, arms crossed, turning his head toward someone off frame to the left with a skeptical squint, mouth closed. Rafael is not in the frame.",
'c':"medium close-up single of Rafael holding the smartphone at chest height with the screen facing his own body (we only see the back of the phone), looking at the camera with a confident half grin, mouth closed. Jorge is not in the frame.",
'd':"medium single of Jorge from a three-quarter angle, hard hat on, looking at the steel structure of the court with a bitter, thoughtful expression, one hand resting on a scaffolding pole, mouth closed. Rafael is not in the frame."}
def g(k,extra=[]):
    r=subprocess.run(['python3',G,'openai',P+O+S+Q[k],f'{k}.png','--tamanho','1024x1536','--qualidade','high','--ref',D+'rafael/rafael_master.png','--ref',D+'jorge/jorge_master.png']+extra,capture_output=True,text=True,timeout=600)
    return k,(r.stdout+r.stderr).strip().splitlines()[-1]
if __name__=='__main__':
    ks=sys.argv[1:] or list(Q)
    if 'a' in ks: print(g('a')); ks=[k for k in ks if k!='a']
    with ThreadPoolExecutor(4) as ex:
        for x in ex.map(lambda k:g(k,['--ref','a.png']),ks): print(x)
