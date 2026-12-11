# P2_05 Claudia, "Deixa eu te mostrar": dois clipes do Omni (quadros do anuncio 5) + lista em TTS + fecho.
import sys,os,json,urllib.request
from concurrent.futures import ThreadPoolExecutor
D='/home/user/licit-conteudo/projects/10-ads-dezembro/'
sys.path.insert(0,D+'storyboard-r1'); import gera_omni as G
os.chdir(os.path.dirname(os.path.abspath(__file__)))
G.VOZ=json.load(open(D+'claudia/voz/VOZ.json'))['voice_id']
G.BASE=("Animate this image as the first frame of a realistic vertical video. Keep the woman's face, hair, glasses, clothes and the office exactly as in the image. Static camera. "
        "She speaks in Brazilian Portuguese with a clear, articulate, brisk voice, in one fluid continuous line at a natural conversational pace, finishing the whole line well before the video ends. Hands stay calm. "
        "Audio: only her voice and quiet office room tone. Do not add music, text or subtitles. ")
G.IMG={'k1':D+'storyboard-r5/g','k2':D+'storyboard-r5/b'}
G.C={
'k1':(7,"With her hands on the laptop keyboard she looks at the camera and says, word for word, confident: \"Vou colocar um C-N-P-J aqui e você vai ver o que o governo quer comprar dessa empresa.\" (C-N-P-J is an acronym spelled letter by letter in Portuguese: cê, ene, pê, jota)."),
'k2':(4,"She says to the camera, word for word, with a small knowing smile: \"Tudo aberto agora. Agora é a sua vez.\""),
}
TTS={'t':'Reforma de UPA em Hortolândia, dois milhões e quatrocentos. Escola em Campina da Lagoa, dois milhões e trezentos. Quadra coberta em Caxambu, um milhão e meio.',
     'f':'Digita o CNPJ da sua empresa e veja as licitações abertas pra ela. Grátis.'}
CHAVE={'t':['hortolândia','caxambu'],'f':['cnpj','grátis']}
def tts(k,n=3):
    best=None
    for i in range(n):
        b={'text':TTS[k],'model_id':'eleven_multilingual_v2','voice_settings':{'stability':0.45,'similarity_boost':0.8,'style':0.3,'speed':1.1}}
        r=urllib.request.Request(f'https://api.elevenlabs.io/v1/text-to-speech/{G.VOZ}?output_format=mp3_44100_128',json.dumps(b).encode(),{'xi-api-key':G.EK,'Content-Type':'application/json'})
        p=f'audio/{k}_t{i}.mp3'; open(p,'wb').write(urllib.request.urlopen(r,timeout=180).read())
        s=json.loads(G.mp('https://api.elevenlabs.io/v1/speech-to-text',[('model_id','scribe_v1'),('language_code','pt'),('timestamps_granularity','word')],p,'file'))
        w=[x for x in s['words'] if x['type']=='word']; d=w[-1]['end']-w[0]['start']
        print(k,i,round(d,2),s['text'],flush=True)
        if all(c in s['text'].lower() for c in CHAVE[k]) and (best is None or d<best[0]): best=(d,i,w)
    d,i,w=best; os.replace(f'audio/{k}_t{i}.mp3',f'omni/{k}_norma.mp3'); json.dump(w,open(f'omni/{k}.json','w'),ensure_ascii=False)
    return k,i,round(d,2)
if __name__=='__main__':
    ks=sys.argv[1:] or list(G.C)+list(TTS)
    with ThreadPoolExecutor(4) as ex: res=list(ex.map(G.gera,[k for k in ks if k in G.C]))
    tot=sum(t for _,_,t in res); [print(r) for r in res]; print('tokens de video',tot,'~US$ %.2f'%(tot*12/1e6))
    for k in ks:
        if k in G.C and os.path.exists(f'omni/{k}.mp4'): print(G.voz(k))
        if k in TTS: print(tts(k))
