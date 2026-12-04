import sys,json,urllib.request
sys.path.insert(0,'../../10-ads-dezembro/storyboard-r1'); import gera_omni as G
V='wHnxjlY53t8X9Oi14Awz'
F={'a1':'Faltam oito dias.','b1':'É até amanhã.','c1':'Prorrogamos até trinta e um de dezembro.','d1':'Comece antes do recesso.',
'n2d':'Quem começa a usar a Profissio Licíte em dezembro tem trinta dias pra usar. Sem cartão.',
'n2c':'Quem começa a usar a Profissio Licíte até trinta e um de dezembro tem trinta dias pra usar. Sem cartão.',
'n2':'Quem começa a usar a Profíssio Licíte até dezenove de dezembro tem trinta dias pra usar. Sem cartão.',
'n5':'Digita o CNPJ da sua empresa e descubra as licitações abertas pra ela. Teste grátis, sem cartão.'}
for k in sys.argv[1:] or list(F):
    b={'text':F[k],'model_id':'eleven_multilingual_v2','voice_settings':{'stability':0.45,'similarity_boost':0.8,'style':0.35,'speed':1.12}}
    if k in('n2','n2c','n2d'): b['previous_text']={'n2c':'Prorrogamos até trinta e um de dezembro.','n2d':'Comece antes do recesso.'}.get(k,'Faltam oito dias.')
    r=urllib.request.Request(f'https://api.elevenlabs.io/v1/text-to-speech/{V}?output_format=mp3_44100_128',json.dumps(b).encode(),{'xi-api-key':G.EK,'Content-Type':'application/json'})
    open(f'audio/{k}.mp3','wb').write(urllib.request.urlopen(r,timeout=120).read())
    s=json.loads(G.mp('https://api.elevenlabs.io/v1/speech-to-text',[('model_id','scribe_v1'),('language_code','pt'),('timestamps_granularity','word')],f'audio/{k}.mp3','file'))
    w=[x for x in s['words'] if x['type']=='word']; json.dump(w,open(f'audio/{k}.json','w'),ensure_ascii=False); print(k,round(w[-1]['end'],2),s['text'])
