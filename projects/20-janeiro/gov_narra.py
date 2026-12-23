# Narracao de "O governo compra isso" (Juliano). uso, dentro da pasta da peca: python3 ../gov_narra.py [n1 ...]; textos em falas.json. n5 e n6 sao fixos.
import sys,json,urllib.request,time
sys.path.insert(0,'../../10-ads-dezembro/storyboard-r1'); import gera_omni as G
V='wHnxjlY53t8X9Oi14Awz'; F=json.load(open('falas.json')); L=list(F)
for k in sys.argv[1:] or L:
    i=L.index(k); b={'text':F[k],'model_id':'eleven_multilingual_v2','voice_settings':{'stability':0.45,'similarity_boost':0.8,'style':0.35,'speed':1.12}}
    if i>0: b['previous_text']=F[L[i-1]]
    r=urllib.request.Request(f'https://api.elevenlabs.io/v1/text-to-speech/{V}?output_format=mp3_44100_128',json.dumps(b).encode(),{'xi-api-key':G.EK,'Content-Type':'application/json'})
    for t in range(4):
        try: a=urllib.request.urlopen(r,timeout=120).read(); break
        except Exception as e: time.sleep(6*(t+1))
    open(f'audio/{k}.mp3','wb').write(a)
    s=json.loads(G.mp('https://api.elevenlabs.io/v1/speech-to-text',[('model_id','scribe_v1'),('language_code','pt'),('timestamps_granularity','word')],f'audio/{k}.mp3','file'))
    w=[x for x in s['words'] if x['type']=='word']; json.dump(w,open(f'audio/{k}.json','w'),ensure_ascii=False); print(k,round(w[-1]['end'],2),s['text'])
