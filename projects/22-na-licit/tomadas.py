import sys,json,base64,urllib.request,os
A=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[A,A+'/../20-janeiro',A+'/../20-janeiro/emp01']
import numpy as np, motor as M, pron as P
V='wHnxjlY53t8X9Oi14Awz'; os.makedirs(A+'/tom',exist_ok=True)
import importlib.util as U; _s=U.spec_from_file_location('nl',A+'/narra.py'); _m=U.module_from_spec(_s); _s.loader.exec_module(_m); T=_m.T
from concurrent.futures import ThreadPoolExecutor
def um(a):
    p,k,i=a; txt=T[p][k]; b={'text':txt,'model_id':'eleven_multilingual_v2','voice_settings':{'stability':[.4,.5,.6,.45,.7][i],'similarity_boost':.8,'style':[.35,.2,.1,.5,0][i],'speed':1.1}}
    r=urllib.request.Request(f'https://api.elevenlabs.io/v1/text-to-speech/{V}/with-timestamps?output_format=mp3_44100_128',json.dumps(b).encode(),{'xi-api-key':M.G.EK,'Content-Type':'application/json'})
    d=json.load(urllib.request.urlopen(r,timeout=100)); o=f'{A}/tom/{p}_{k}_{i}.mp3'; open(o,'wb').write(base64.b64decode(d['audio_base64'])); al=d['alignment']; t=''.join(al['characters']); S=al['character_start_times_seconds']; E=al['character_end_times_seconds']; x=P.pcm(o); r=[]
    if 'Licíti' in t:
        for w,cs in (('Profício',(2,4,6)),('Licíti',(1,3,5))):
            q=t.index(w)
            for c in cs:
                s=x[int(S[q+c]*16000):int(E[q+c]*16000)]; e=[20*np.log10(np.sqrt((s[j:j+480]**2).mean())+1e-9) for j in range(0,max(len(s)-480,1),160)]; r.append(f'{w[c]} {len(s)/16000:.2f}s {max(e):.0f}dB')
    else:
        n=int(E[-1]*16000)-1; r=[f'{P.f0(x[int((E[-1]-d1)*16000):int((E[-1]-d2)*16000)])}' for d1,d2 in((.8,.55),(.5,.3),(.3,.1))]
    return f'{p} {k} {i} {E[-1]:.2f}s '+' | '.join(r)+' :: '+str(M.stt(o)[0])
if __name__=='__main__':
    with ThreadPoolExecutor(3) as ex:
        for r in ex.map(um,[('pergunta','n1',i) for i in range(4)]+[(p,k,i) for p,k in (('pergunta','n6b'),('aberto','n2')) for i in range(5)]): print(r,flush=True)
