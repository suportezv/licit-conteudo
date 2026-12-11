# P2_03 secretario de obras: quatro clipes do Omni + voz dele; fala da Licit e fecho em TTS.
import sys,os,json,urllib.request
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0,'/home/user/licit-conteudo/projects/10-ads-dezembro/storyboard-r1'); import gera_omni as G
os.chdir(os.path.dirname(os.path.abspath(__file__)))
G.VOZ=json.load(open('voz/VOZ.json'))['voice_id']
G.BASE=("Animate this image as the first frame of a realistic vertical video. Keep the man's face, hair, clothes and the place exactly as in the image. Static camera. "
        "He speaks in Brazilian Portuguese with a warm, slightly husky, plain-spoken voice, in one fluid continuous line at a natural conversational pace, finishing the whole line well before the video ends. "
        "Audio: only his voice and quiet outdoor ambience. Do not add music, text or subtitles. ")
P=os.path.abspath('.')+'/'
G.IMG={'s1':P+'a','s2':P+'b','s3':P+'c','s4':P+'d'}
G.C={
's1':(6,"Holding the rolled plan, he says to the camera, word for word, honest and a bit worried: \"Tenho um milhão e duzentos pra asfaltar três ruas. E estou com medo de dar deserta.\""),
's2':(5,"He gestures once toward the empty dirt street behind him and says, word for word: \"Deserta é quando ninguém aparece. Aí começa tudo de novo.\""),
's3':(5,"Sitting at his desk he says to the camera, word for word, matter-of-fact: \"Eu publico tudo no P-N-C-P. Tá lá pra qualquer empresa ver.\" (P-N-C-P is an acronym spelled letter by letter in Portuguese: pê, ene, cê, pê)."),
's4':(4,"Looking straight into the camera he says, word for word, sincere: \"Aparece. Eu preciso de você.\""),
}
TTS={'t':'A Profissio Licíte cruza o que está aberto com o CNPJ da sua empresa. Olha essa: Braço do Trombudo, Santa Catarina. Asfalto, um milhão e novecentos mil.',
     'f':'Digita o CNPJ da sua empresa e veja as licitações abertas pra ela. Grátis.'}
CHAVE={'t':['trombudo','asfalto'],'f':['cnpj','grátis']}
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
