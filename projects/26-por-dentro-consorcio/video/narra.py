import time,json,os,sys,urllib.request
from concurrent.futures import ThreadPoolExecutor
from falas import T
sys.path.insert(0,'../../10-ads-dezembro/storyboard-r1'); import gera_omni as G
O=list(T)
def f(k):
    i=O.index(k); b={'text':T[k],'model_id':'eleven_multilingual_v2','voice_settings':{'stability':.42,'similarity_boost':.8,'style':.4,'use_speaker_boost':True,'speed':1.13}}
    if i and i+1<len(O): b['previous_text']=T[O[i-1]]
    if i+1<len(O): b['next_text']=T[O[i+1]]
    r=urllib.request.Request('https://api.elevenlabs.io/v1/text-to-speech/wHnxjlY53t8X9Oi14Awz?output_format=mp3_44100_128',json.dumps(b).encode(),{'xi-api-key':G.EK,'Content-Type':'application/json'})
    p=f'audio/{k}.mp3'
    for t in range(6):
        try: b=urllib.request.urlopen(r,timeout=180).read(); break
        except urllib.request.HTTPError as e: print(k,e.code,e.read()[:160],flush=True); time.sleep(6*(t+1))
    open(p,'wb').write(b)
    s=json.loads(G.mp('https://api.elevenlabs.io/v1/speech-to-text',[('model_id','scribe_v1'),('language_code','pt'),('timestamps_granularity','word')],p,'file')); w=[x for x in s['words'] if x['type']=='word']; json.dump(w,open(f'audio/{k}.json','w'),ensure_ascii=False)
    return k,round(w[-1]['end']-w[0]['start'],2),s['text']
with ThreadPoolExecutor(2) as e:
    R=list(e.map(f,sys.argv[1:] or O))
for r in R: print(*r)
print(sum(r[1] for r in R))
