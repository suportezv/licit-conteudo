# P2_01 Norma, "Uma so": tres clipes do Omni + voz da Norma; fala do cartao e fecho em TTS da voz dela.
import sys,os,json,urllib.request
from concurrent.futures import ThreadPoolExecutor
R1='/home/user/licit-conteudo/projects/10-ads-dezembro/'
sys.path.insert(0,R1+'storyboard-r1'); import gera_omni as G
FL="She speaks in one fluid continuous line at a natural conversational pace, finishing well before the video ends. "
G.IMG={'c1':R1+'storyboard-r1/q01','c2':R1+'storyboard-r1/q02b','c4':R1+'storyboard-r2/r03'}
G.C={
'c1':(5,FL+"She glances from the monitor to the camera and says, word for word, dry and a little incredulous: \"Abri um pregão de quatrocentos mil reais. Apareceu uma empresa.\" ('pregão' is pronounced pre-GAUN)."),
'c2':(7,FL+"For the first half second her hands stay resting on the files. On the first word 'Uma' she lifts her right hand next to her face showing EXACTLY ONE finger: only the index finger extended, thumb and the other three fingers folded closed. Never two fingers. Then she lowers the hand and continues, word for word, calm and frank: \"Uma. Eu não posso ligar pra sua empresa. Mas você pode ver o que eu publiquei.\""),
'c4':(6,FL+"With her arms crossed she says to the camera, word for word, firm and kind, with a tiny smile at the end: \"Eu não garanto que você ganha. Mas quem não aparece, não ganha.\""),
}
TTS={'c3':'[casually] Olha essa: reforma de escola em Indaial, Santa Catarina. Quatrocentos e sessenta mil reais.',
     'f':'[warmly] Digita o CNPJ da sua empresa e veja as licitações abertas pra ela. Grátis.'}
CHAVE={'c3':['indaial','santa catarina'],'f':['cnpj','grátis']}
def tts(k,n=3):
    best=None
    for i in range(n):
        b={'text':TTS[k],'model_id':'eleven_v3','language_code':'pt','voice_settings':{'stability':0.5,'similarity_boost':0.8}}
        r=urllib.request.Request(f'https://api.elevenlabs.io/v1/text-to-speech/{G.VOZ}?output_format=mp3_44100_128',json.dumps(b).encode(),{'xi-api-key':G.EK,'Content-Type':'application/json'})
        p=f'audio/{k}_t{i}.mp3'; open(p,'wb').write(urllib.request.urlopen(r,timeout=180).read())
        s=json.loads(G.mp('https://api.elevenlabs.io/v1/speech-to-text',[('model_id','scribe_v1'),('language_code','pt'),('timestamps_granularity','word')],p,'file'))
        w=[x for x in s['words'] if x['type']=='word']; d=w[-1]['end']-w[0]['start']
        print(k,i,round(d,2),s['text'],flush=True)
        ok=all(p in s['text'].lower() for p in CHAVE.get(k,[]))
        if ok and (best is None or d<best[0]): best=(d,i,w)
    d,i,w=best; os.replace(f'audio/{k}_t{i}.mp3',f'omni/{k}_norma.mp3'); json.dump(w,open(f'omni/{k}.json','w'),ensure_ascii=False)
    return k,i,round(d,2)
if __name__=='__main__':
    os.chdir(os.path.dirname(os.path.abspath(__file__)))
    ks=sys.argv[1:] or list(G.C)+list(TTS)
    with ThreadPoolExecutor(4) as ex: res=list(ex.map(G.gera,[k for k in ks if k in G.C]))
    tot=sum(t for _,_,t in res); [print(r) for r in res]; print('tokens de video',tot,'~US$ %.2f'%(tot*12/1e6))
    for k in ks:
        if k in G.C and os.path.exists(f'omni/{k}.mp4'): print(G.voz(k))
        if k in TTS: print(tts(k))
