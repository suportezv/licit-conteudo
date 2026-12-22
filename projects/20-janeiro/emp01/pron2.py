import sys,json,base64,urllib.request; sys.path.insert(0,'..'); import motor as M, pron as P, numpy as np
from concurrent.futures import ThreadPoolExecutor
def um(a):
    n,m,l,i=a; txt=f'Agora eu coloquei o CNPJ na {n} {l} e vejo o que tá aberto pra minha empresa.'
    b={'text':txt,'model_id':'eleven_multilingual_v2','voice_settings':{'stability':.6,'similarity_boost':.8,'style':.1,'speed':1.05}}
    r=urllib.request.Request(f"https://api.elevenlabs.io/v1/text-to-speech/{M.voz_id('nando')}/with-timestamps?output_format=mp3_44100_128",json.dumps(b).encode(),{'xi-api-key':M.G.EK,'Content-Type':'application/json'})
    d=json.load(urllib.request.urlopen(r,timeout=120)); p=f'audio/q_{m}_{l}_{i}.mp3'; open(p,'wb').write(base64.b64decode(d['audio_base64'])); al=d['alignment']; json.dump(al,open(p+'.json','w'))
    t=''.join(al['characters']); S=al['character_start_times_seconds']; E=al['character_end_times_seconds']; x=P.pcm(p); o=[]
    for w,cs in ((n,(2,4)),(l,(1,3,5))):   # pico de energia por vogal
        k=t.index(w)
        for c in ((2,4,6) if w==n else (1,3,5)):
            s=x[int(S[k+c]*16000):int(E[k+c]*16000)]; q=[20*np.log10(np.sqrt((s[j:j+480]**2).mean())+1e-9) for j in range(0,max(len(s)-480,1),160)]; o.append(f"{w[c]} {len(s)/16000:.2f}s {max(q):.0f}dB {P.f0(s)}Hz")
    return p,' | '.join(o),M.stt(p)[0]
if __name__=='__main__':
    L=[('Profício','A',l,i) for l in ('Licíti','Licíte') for i in range(5)]+[('Profíssio','B',l,i) for l in ('Licíti',) for i in range(4)]
    with ThreadPoolExecutor(3) as ex:
        for r in ex.map(um,L): print(*r,sep='\n   ',flush=True)
