# Tomadas de uma frase com "Profício Licíti", com medida de cada vogal. uso: marca.py; escolher pela medida e instalar com instala().
import sys,os,json,base64,urllib.request; A=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[A,A+'/emp01']; import motor as M, pron as P, numpy as np
from concurrent.futures import ThreadPoolExecutor
FR={'norma':'Na Profício Licíti, você pergunta pro edital, e a resposta vem com a página.','bia':'Eu coloquei o CNPJ da empresa na Profício Licíti. Olha o que apareceu: pintar a quadra do ginásio de Três Coroas. Duzentos e trinta mil reais.','juliano':'Na Profício Licíti, você vê no resumo do edital se ele pede atestado, de quê e de quanto.'}
def um(a):
    v,i=a; vid='wHnxjlY53t8X9Oi14Awz' if v=='juliano' else M.voz_id(v); st=[.4,.5,.6,.75,.85][i]; b={'text':FR[v],'model_id':'eleven_multilingual_v2','voice_settings':{'stability':st,'similarity_boost':.8,'style':[.3,.15,.1,0,0][i],'speed':1.1}}
    r=urllib.request.Request(f'https://api.elevenlabs.io/v1/text-to-speech/{vid}/with-timestamps?output_format=mp3_44100_128',json.dumps(b).encode(),{'xi-api-key':M.G.EK,'Content-Type':'application/json'}); d=json.load(urllib.request.urlopen(r,timeout=120))
    p=f'{A}/tom/{v}_{i}.mp3'; open(p,'wb').write(base64.b64decode(d['audio_base64'])); al=d['alignment']; t=''.join(al['characters']); S=al['character_start_times_seconds']; E=al['character_end_times_seconds']; x=P.pcm(p); o=[]
    for w,cs in(('Profício',(2,4,6)),('Licíti',(1,3,5))):
        for c in cs:
            k=t.index(w)+c; s=x[int(S[k]*16000):int(E[k]*16000)]; q=[20*np.log10(np.sqrt((s[j:j+480]**2).mean())+1e-9) for j in range(0,max(len(s)-480,1),160)]; o.append(f'{w[c]} {len(s)/16000:.2f}s {max(q):.0f}')
    return v,i,round(E[-1],1),' | '.join(o),M.stt(p)[0]
if __name__=='__main__':
    os.makedirs(A+'/tom',exist_ok=True)
    with ThreadPoolExecutor(3) as ex:
        for r in ex.map(um,[(v,i) for v in FR for i in range(5)]): print(*r,flush=True)
