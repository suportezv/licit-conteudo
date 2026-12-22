# Motor comum de janeiro: clipe do Omni com camera viva + voz do personagem (speech-to-speech) + TTS v3 para fala sobre tela.
import sys,os,json,urllib.request,base64
from concurrent.futures import ThreadPoolExecutor
AD='/home/user/licit-conteudo/projects/10-ads-dezembro/'; sys.path.insert(0,AD+'storyboard-r1'); import gera_omni as G
AQ=os.path.dirname(os.path.abspath(__file__))+'/'
BASE=("Animate this image as the first frame of a realistic vertical documentary video. Keep faces, hair, clothes, location, neutral white balance and light exactly as in the image. "
 "Handheld camera with very subtle natural breathing movement, no zoom, no cuts. Natural micro-expressions, blinking and small body shifts, alive but restrained. "
 "Only ONE person speaks, in Brazilian Portuguese, in one fluid continuous line at a natural conversational pace, finishing the whole line well before the video ends. Anyone else stays silent with the mouth closed, listening and reacting. "
 "Audio: only that one voice and quiet room or street tone. Do not add music, text or subtitles. ")
def voz_id(n): return json.load(open(AD+'norma/voz/VOZ.json' if n=='norma' else AQ+f'vozes/{n}.json'))['voice_id']
def stt(p):
    s=json.loads(G.mp('https://api.elevenlabs.io/v1/speech-to-text',[('model_id','scribe_v1'),('language_code','pt'),('timestamps_granularity','word')],p,'file')); return s['text'],[w for w in s['words'] if w['type']=='word']
def tts(k,txt,voz,chave,n=3,modelo='eleven_v3'):
    best=None
    for i in range(n):
        b={'text':txt,'model_id':'eleven_v3','language_code':'pt','voice_settings':{'stability':0.5}}
        if modelo!='eleven_v3': b={'text':txt,'model_id':modelo,'voice_settings':{'stability':0.45,'similarity_boost':0.8,'style':0.3,'speed':1.1}}
        r=urllib.request.Request(f'https://api.elevenlabs.io/v1/text-to-speech/{voz_id(voz)}?output_format=mp3_44100_128',json.dumps(b).encode(),{'xi-api-key':G.EK,'Content-Type':'application/json'})
        p=f'audio/{k}_t{i}.mp3'; open(p,'wb').write(urllib.request.urlopen(r,timeout=180).read()); t,w=stt(p); d=w[-1]['end']-w[0]['start']; print(k,i,round(d,2),t,flush=True)
        if all(c in t.lower() for c in chave) and (best is None or d<best[0]): best=(d,i,w)
    if not best: print('SEM TOMADA BOA',k); return
    os.replace(f'audio/{k}_t{best[1]}.mp3',f'omni/{k}_norma.mp3'); json.dump(best[2],open(f'omni/{k}.json','w'),ensure_ascii=False)
def roda(C,IMG,VOZ,TTS,ks):
    """C={id:(seg,prompt)}; IMG={id:quadro sem .png}; VOZ={id:personagem}; TTS={id:(texto,personagem,[palavras que precisam sair])}"""
    G.BASE=BASE; G.C=C; G.IMG=IMG; ks=ks or list(C)+list(TTS)
    with ThreadPoolExecutor(4) as ex: res=list(ex.map(G.gera,[k for k in ks if k in C]))
    tot=sum(t for _,_,t in res); [print(r) for r in res]; print('tokens',tot,'US$ %.2f'%(tot*12/1e6),flush=True)
    for k in ks:
        if k in C and os.path.exists(f'omni/{k}.mp4') and k in VOZ: G.VOZ=voz_id(VOZ[k]); print(G.voz(k),flush=True)
        if k in TTS: tts(k,*TTS[k])
