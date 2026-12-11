# P2_04 Socios no canteiro: tres clipes do Omni (um falante por clipe) + falas do Rafael em TTS sobre as telas.
import sys,os,json,urllib.request
from concurrent.futures import ThreadPoolExecutor
D='/home/user/licit-conteudo/projects/10-ads-dezembro/'
sys.path.insert(0,D+'storyboard-r1'); import gera_omni as G
os.chdir(os.path.dirname(os.path.abspath(__file__)))
VOZ={'j':json.load(open(D+'jorge/voz/VOZ.json'))['voice_id'],'f':json.load(open(D+'rafael/voz/VOZ.json'))['voice_id']}
G.BASE=("Animate this image as the first frame of a realistic vertical video. Keep the faces, hair, clothes and the construction site exactly as in the image. Static camera. "
        "Only ONE person speaks in this clip, in Brazilian Portuguese, in one fluid continuous line at a natural conversational pace, finishing the whole line well before the video ends. Anyone else in the frame stays silent with the mouth closed. "
        "Audio: only that one voice and quiet outdoor construction ambience far away. Do not add music, text or subtitles. ")
J="The older man with the grey moustache speaks with a deep, dry, slow voice. "
R="The young man with glasses and beard speaks with a light, quick, friendly voice. "
P=os.path.abspath('.')+'/'
G.IMG={'f01':P+'a9','j02':P+'b','f03':P+'c','j04':P+'d'}
G.C={
'f01':(6,R+"Looking up from the phone to the camera, excited, he says, word for word: \"Um milhão e meio pra construir uma quadra coberta numa escola. É exatamente o que a gente faz.\" The older man beside him stays silent."),
'j02':(4,J+"Arms crossed, he turns to the young man off frame and says, word for word, suspicious: \"E onde você achou isso?\""),
'f03':(5,R+"He lifts the phone a little and says to the camera, word for word, pleased: \"Coloquei o C-N-P-J da construtora. Veio essa e mais duas.\" (C-N-P-J is an acronym spelled letter by letter in Portuguese: cê, ene, pê, jota). Hands otherwise still."),
'j04':(6,J+"Looking at the structure, then turning his eyes to the camera, he says, word for word, bitter: \"Em dois mil e quatro eu perdi uma obra por causa de uma certidão vencida.\""),
}
TTS={'t1':'Caxambu, Minas Gerais. Proposta até três de fevereiro.',
     't2':'Agora a Profissio Licíte avisa antes: a exigência, a página do edital e a validade da certidão.',
     'f':'Digita o CNPJ da sua empresa e veja as licitações abertas pra ela. Grátis.'}
CHAVE={'t1':['caxambu','fevereiro'],'t2':['edital','certidão'],'f':['cnpj','grátis']}
def tts(k,n=3):
    best=None
    for i in range(n):
        b={'text':TTS[k],'model_id':'eleven_multilingual_v2','voice_settings':{'stability':0.45,'similarity_boost':0.8,'style':0.3,'speed':1.08}}
        r=urllib.request.Request(f'https://api.elevenlabs.io/v1/text-to-speech/{VOZ["f"]}?output_format=mp3_44100_128',json.dumps(b).encode(),{'xi-api-key':G.EK,'Content-Type':'application/json'})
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
        if k in G.C and os.path.exists(f'omni/{k}.mp4'): G.VOZ=VOZ[k[0]]; print(G.voz(k))
        if k in TTS: print(tts(k))
