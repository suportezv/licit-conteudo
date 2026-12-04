# Dona Norma responde #4: o que eu queria que todo fornecedor soubesse em 2027. Clipes do Omni + voz da Norma; duas falas em TTS sobre telas.
import sys,os,json,urllib.request,subprocess
R1='/home/user/licit-conteudo/projects/10-ads-dezembro/'
sys.path.insert(0,R1+'storyboard-r1'); import gera_omni as G
from concurrent.futures import ThreadPoolExecutor
G.VOZ=json.load(open(R1+'norma/voz/VOZ.json'))['voice_id']
FL="She speaks in one fluid continuous line at a natural conversational pace, finishing well before the video ends. Her hands stay still unless described. "
VERDE="The computer monitor stays completely still and its screen stays a flat solid bright green rectangle the whole time (it is a chroma key, do not change it, nothing appears on it). Her hands never go in front of the screen. "
G.IMG={'e1':R1+'storyboard-r1/q10','e4':R1+'storyboard-r1/q06'}
G.C={
'e1':(7,FL+"She looks at the camera and says, word for word, warm and direct: \"Três coisas que eu queria que todo fornecedor soubesse pra dois mil e vinte e sete.\""),
'e4':(8,FL+"She says to the camera, word for word, firm and kind: \"Terceiro: apareça. Eu não posso te ligar. Eu publico o edital e espero quem leu.\""),
}
TTS={'e2':'Primeiro: leia o edital antes de dizer que não é pra você.','e3':'Segundo: documento em dia na data da sessão.'}
def tts(k):
    b={'text':TTS[k],'model_id':'eleven_multilingual_v2','voice_settings':{'stability':0.5,'similarity_boost':0.8,'style':0.2,'speed':1.15}}
    r=urllib.request.Request(f'https://api.elevenlabs.io/v1/text-to-speech/{G.VOZ}?output_format=mp3_44100_128',json.dumps(b).encode(),{'xi-api-key':G.EK,'Content-Type':'application/json'})
    open(f'audio/{k}.mp3','wb').write(urllib.request.urlopen(r,timeout=120).read())
    s=json.loads(G.mp('https://api.elevenlabs.io/v1/speech-to-text',[('model_id','scribe_v1'),('language_code','pt'),('timestamps_granularity','word')],f'audio/{k}.mp3','file'))
    json.dump([w for w in s['words'] if w['type']=='word'],open(f'audio/{k}.json','w'),ensure_ascii=False); return k,s['text']
if __name__=='__main__':
    ks=sys.argv[1:] or list(G.C)+list(TTS)
    with ThreadPoolExecutor(4) as ex: res=list(ex.map(G.gera,[k for k in ks if k in G.C]))
    tot=0
    for k,st,tok in res: print(k,st,tok); tot+=tok
    print('tokens de video',tot,'~US$ %.2f'%(tot*12/1e6))
    for k in ks:
        if k in G.C and os.path.exists(f'omni/{k}.mp4'): print(G.voz(k))
        if k in TTS: print(tts(k))
