# cinco tomadas da linha com o nome da marca. uso: python3 toma.py <pasta/video> <k> | i <pasta/video> <k> <n>
import sys,json,base64,urllib.request,os,shutil
A='/home/user/licit-conteudo/projects/'; sys.path[:0]=[A+'20-janeiro',A+'20-janeiro/emp01']
import numpy as np, motor as M, pron as P
from concurrent.futures import ThreadPoolExecutor
V='wHnxjlY53t8X9Oi14Awz'; ins=sys.argv[1]=='i'; d,k=sys.argv[2 if ins else 1:][:2]; sys.path.insert(0,d); from falas import T
o=lambda i:f'{d}/tmp/t{k}_{i}.mp3'
if ins:
    n=sys.argv[4]; shutil.copy(o(n),f'{d}/audio/{k}.mp3'); w=M.stt(o(n)); json.dump(w[1],open(f'{d}/audio/{k}.json','w'),ensure_ascii=False); print(w[0]); sys.exit()
def um(i):
    t0=T[k]; b={'text':t0,'model_id':'eleven_multilingual_v2','voice_settings':{'stability':[.4,.5,.6,.45,.7][i],'similarity_boost':.8,'style':[.35,.2,.1,.5,0][i],'speed':1.1}}
    r=urllib.request.Request(f'https://api.elevenlabs.io/v1/text-to-speech/{V}/with-timestamps?output_format=mp3_44100_128',json.dumps(b).encode(),{'xi-api-key':M.G.EK,'Content-Type':'application/json'})
    import time
    for z in range(5):
        try: j=json.load(urllib.request.urlopen(r,timeout=100)); break
        except urllib.error.HTTPError: time.sleep(5)
    open(o(i),'wb').write(base64.b64decode(j['audio_base64'])); al=j['alignment']; t=''.join(al['characters']); S=al['character_start_times_seconds']; E=al['character_end_times_seconds']; x=P.pcm(o(i)); r=[]
    for w,cs in (('Profício',(2,4,6)),('Licíti',(1,3,5))):
        q=t.index(w)
        for c in cs: s=x[int(S[q+c]*16000):int(E[q+c]*16000)]; e=[20*np.log10(np.sqrt((s[h:h+480]**2).mean())+1e-9) for h in range(0,max(len(s)-480,1),160)]; r.append(f'{w[c]} {len(s)/16000:.2f}s {max(e):.0f}dB')
    return f'{k} {i} {E[-1]:.2f}s '+' | '.join(r)+' :: '+str(M.stt(o(i))[0])
with ThreadPoolExecutor(2) as ex:
    for r in ex.map(um,range(5)): print(r,flush=True)
