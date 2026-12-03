# Dona Norma responde #1: por que a pregoeira nao chama a empresa da cidade. Clipes do Omni + voz da Norma por speech-to-speech.
import sys,os,json
R1='/home/user/licit-conteudo/projects/10-ads-dezembro/'
sys.path.insert(0,R1+'storyboard-r1'); import gera_omni as G
from concurrent.futures import ThreadPoolExecutor
G.VOZ=json.load(open(R1+'norma/voz/VOZ.json'))['voice_id']
FL="She speaks in one fluid continuous line at a natural conversational pace, finishing well before the video ends. Her hands stay still unless described. "
G.IMG={'d1':R1+'storyboard-r1/q10','d2':R1+'storyboard-r2/r07','d3':R1+'storyboard-r1/q07','d4':R1+'storyboard-r1/q05','d5':R1+'storyboard-r2/r05','d6':R1+'storyboard-r1/q02b','d7':R1+'storyboard-r1/q08g'}
VERDE="The computer monitor stays completely still and its screen stays a flat solid bright green rectangle the whole time (it is a chroma key, do not change it, nothing appears on it). Her hands never go in front of the screen. "
G.C={
'd1':(6,FL+"She looks at the camera with a dry, knowing look and says, word for word, as if repeating a question she hears every day: \"Por que você não chama a empresa daqui pra participar da licitação?\""),
'd2':(6,FL+"She lowers her glasses a little and says to the camera, word for word, patient: \"Porque se eu chamo uma, eu tô escolhendo quem disputa.\""),
'd3':(6,FL+"She says to the camera, word for word, firm and calm: \"E a lei não deixa eu escolher. Tem que ser igual pra todo mundo.\""),
'd4':(6,FL+"Pointing her pen at the monitor beside her, she says to the camera, word for word: \"Então eu faço o que a lei manda. Publico o edital no P-N-C-P.\" (P-N-C-P is an acronym spelled letter by letter in Portuguese: pê, ene, cê, pê)."),
'd5':(6,FL+"With her arms crossed she says to the camera, word for word, a little resigned: \"Quem viu, participa. Quem não viu, nem fica sabendo.\""),
'd6':(6,FL+"She leans slightly toward the camera and says, word for word, warm and direct: \"Se a sua empresa quer vender pro governo, quem procura é você.\""),
'd7':(5,VERDE+FL+"With one hand on the side of the monitor frame she says to the camera, word for word, with a small smile: \"E a Profíssio Licíti procura junto.\" ('Profíssio Licíti' is a product name, pronounced pro-FEE-see-oh lee-SEE-chee)."),
}
if __name__=='__main__':
    ks=sys.argv[1:] or list(G.C)
    with ThreadPoolExecutor(4) as ex: res=list(ex.map(G.gera,ks))
    tot=0
    for k,st,tok in res: print(k,st,tok); tot+=tok
    print('tokens de video',tot,'~US$ %.2f'%(tot*12/1e6))
    for k in ks:
        if os.path.exists(f'omni/{k}.mp4'): print(G.voz(k))
