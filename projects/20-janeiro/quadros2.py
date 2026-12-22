# Quadros iniciais de 13/01 (Dona Norma, corredor) e 15/01 (pai e filha).
import quadros as Q0,sys,os
from concurrent.futures import ThreadPoolExecutor
CO=Q0.D+'norma_corredor.png'; RL=Q0.REAL
N="Same woman, same clothes, same long public building corridor with tall windows and checkered floor, same neutral daylight and same single vivid lime green folder as in Attachment 1. "
PF="A small Brazilian building-painting company depot in the morning: steel shelves with plain unlabelled white paint cans, aluminium ladders, rollers, a drop cloth, a simple white table with an open laptop, big open roll-up door with clean cool daylight. The only vivid lime green object is one paint tray. "
P="A 68-year-old Brazilian man, the founder: thin, tanned light-brown skin, short white hair, trimmed white moustache, faded navy work shirt with tiny white paint specks. "
FI="A 33-year-old Brazilian woman, his daughter: medium-brown skin, straight dark shoulder-length hair tucked behind one ear, light grey t-shirt under an open dark green overshirt. "
E="Same two people, same clothes, same depot and same clean cool morning light as in Attachment 1. "
Q0.Q.update({
'norma06/a':(N+"She has just stopped walking, the folders under her left arm, and holds a dark smartphone up in her right hand at chest height, screen facing her and not visible, looking at the camera with a tired, amused, 'again?' expression. Medium shot, handheld feel, a civil servant passing blurred in the background."+RL,CO),
'norma06/b':(N+"Tight three-quarter close-up in the corridor beside a window, she looks straight at the camera, fair and firm, mouth closed, the phone lowered out of frame, corridor blurred behind."+RL,CO),
'norma06/c':(N+"She leans her shoulder on the corridor wall by the window, arms holding the lime green folder against her chest, one eyebrow raised, dry humorous look at the camera. Waist-up, slightly from below."+RL,CO),
'norma06/d':(N+"She stands by a tall window next to a small plain side table with a thermos, holding a small white coffee cup at chest height, relaxed discreet smile at the camera. Medium close-up. The lime green folder rests on the table."+RL,CO),
'emp02/a':(PF+P+FI+"They are at the table: he is standing, arms crossed, sceptical, looking at her; she is seated at the laptop, looking up at him with patient affection. Medium two-shot from the front of the table, laptop seen from behind."+RL,None),
'emp02/b':(E+"Over her shoulder: the father in focus, medium close-up, arms crossed, stubborn, looking at her. Her shoulder and hair blurred in the foreground."+RL,'emp02/a.png'),
'emp02/c':(E+"Reverse angle, over his shoulder: the daughter in focus, seated at the laptop, medium close-up, looking up at him with a calm half smile. His navy shoulder blurred in the foreground."+RL,'emp02/a.png'),
'emp02/d':(E+"Now he has sat down beside her, leaning in toward the laptop, brow furrowed with real curiosity, squinting at the screen; she watches him, holding back a smile. Laptop seen from behind. Reading glasses lie on the table. Medium two-shot."+RL,'emp02/a.png'),
})
def f(k):
    if Q0.Q[k][1]: return Q0.f(k)
    if os.path.exists(k+'.png'): return k,'existe'
    import subprocess; q=subprocess.run(['python3','../../scripts/gera_imagem.py','openai',Q0.Q[k][0],k+'.png','--tamanho','1024x1536','--modelo','gpt-image-2','--qualidade','high'],capture_output=True,text=True,timeout=500); return k,(q.stdout+q.stderr)[-100:]
if __name__=='__main__':
    ks=sys.argv[1:] or [k for k in Q0.Q if k[:7] in('norma06','emp02/a')]
    with ThreadPoolExecutor(5) as e:
        for r in e.map(f,ks): print(r,flush=True)
