# Quadros iniciais da quinzena 1 (gpt-image-2), a partir dos testes de luz aprovados em 18-direcao-janeiro.
import subprocess,sys,os
from concurrent.futures import ThreadPoolExecutor
D='../18-direcao-janeiro/'; NE=D+'norma_expediente.png'; EM=D+'empresarios.png'
REAL=" Looks like a frame from a contemporary Brazilian documentary series shot on a digital cinema camera, natural skin texture, imperfect real location, no text, no logos, no coat of arms. Vertical 9:16, lower quarter calm. Neutral white balance, absolutely no yellow, sepia or orange cast."
N="Same woman, same clothes, same office, same clean 5600K window light and same single vivid lime green folder as in Attachment 1. "
E="Same two people, same clothes, same van and workshop, same cool clean morning light as in Attachment 1. "
Q={
'norma05/b':(N+"New camera position: medium shot from the other side of the desk, slightly low. She is seated, reading glasses on, an open proposal in front of her and a pen in her right hand resting on the paper, looking up at the camera with a sceptical half smile."+REAL,NE),
'norma05/c':(N+"New camera position: tight close-up of her face, three-quarter angle, 85mm lens, grey cabinets softly blurred behind, serious and fair expression, looking at the camera, mouth closed."+REAL,NE),
'norma05/d':(N+"Insert shot from above: only her hands on the desk, the pen tip resting on one line of a printed proposal whose text is too blurred to read, the lime green folder at the edge of the frame."+REAL,NE),
'norma05/e':(N+"She is standing at the grey steel cabinet by the window, waist-up, holding the closed lime green folder against her chest, relaxed, warm discreet smile, looking at the camera, mouth closed."+REAL,NE),
'emp01/b':(E+"Over her shoulder: the man in focus, medium close-up, leaning on the van, about to speak, looking at her. Her shoulder and hair blurred in the foreground."+REAL,EM),
'emp01/c':(E+"Reverse angle, over his shoulder: the woman in focus, medium close-up, holding the paper coffee cup, curious, looking at him. His shoulder in dark green polo blurred in the foreground."+REAL,EM),
'emp01/d':(E+"Side by side now, both looking down at the phone he holds between them at chest height, phone seen from behind so its screen is not visible, she leans in with one eyebrow raised. Medium two-shot."+REAL,EM),
}
def f(k):
    if os.path.exists(k+'.png'): return k,'existe'
    p,r=Q[k]; q=subprocess.run(['python3','../../scripts/gera_imagem.py','openai',p,k+'.png','--tamanho','1024x1536','--modelo','gpt-image-2','--qualidade','high','--ref',r],capture_output=True,text=True,timeout=500); return k,q.returncode,(q.stdout+q.stderr)[-150:]
if __name__=="__main__":
  with ThreadPoolExecutor(4) as e:
    for r in e.map(f,sys.argv[1:] or Q): print(r,flush=True)
