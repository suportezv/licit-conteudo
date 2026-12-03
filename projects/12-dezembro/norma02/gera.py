# Dona Norma responde #2: o que mais tira empresa boa do pregao. Clipes do Omni + voz da Norma; tres falas em TTS sobre telas.
import sys,os,json,urllib.request,subprocess
R1='/home/user/licit-conteudo/projects/10-ads-dezembro/'
sys.path.insert(0,R1+'storyboard-r1'); import gera_omni as G
from concurrent.futures import ThreadPoolExecutor
G.VOZ=json.load(open(R1+'norma/voz/VOZ.json'))['voice_id']
FL="She speaks in one fluid continuous line at a natural conversational pace, finishing well before the video ends. Her hands stay still unless described. "
VERDE="The computer monitor stays completely still and its screen stays a flat solid bright green rectangle the whole time (it is a chroma key, do not change it, nothing appears on it). Her hands never go in front of the screen. "
G.IMG={'e1':R1+'storyboard-r1/q10','e2':R1+'storyboard-r2/r03','e6':R1+'storyboard-r1/q06','e7':R1+'storyboard-r1/q08g'}
G.C={
'e1':(5,FL+"She looks at the camera and says, word for word, with a dry knowing look: \"Sabe o que mais tira empresa boa do pregão?\""),
'e2':(5,FL+"With her arms crossed she says to the camera, word for word, slowly: \"Não é o preço. É papel.\""),
'e6':(8,FL+"She says to the camera, word for word, serious and fair: \"Se faltou e não dá pra corrigir na diligência, eu tenho que inabilitar. Mesmo com o melhor preço.\""),
'e7':(6,VERDE+FL+"With one hand on the side of the monitor frame she says to the camera, word for word: \"Na Profíssio Licíti, cada exigência vem com a página do edital.\" ('Profíssio Licíti' is a product name, pronounced pro-FEE-see-oh lee-SEE-chee)."),
}
TTS={'e3':'Certidão que venceu na semana da sessão.','e4':'Declaração que o edital pedia e ninguém mandou.','e5':'Atestado que não prova o que o edital exige.'}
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
