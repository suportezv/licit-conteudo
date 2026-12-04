# O governo compra isso #4: ar-condicionado (Ancine, Rio de Janeiro). Narracao do Juliano.
import sys,json,urllib.request
sys.path.insert(0,'../../10-ads-dezembro/storyboard-r1'); import gera_omni as G
V='wHnxjlY53t8X9Oi14Awz'
F={'n1':'Quem instala ar-condicionado também vende pro governo.',
'n2':'Olha essa. A Ancine, no Rio de Janeiro. Um milhão e oitocentos mil reais em cento e dezenove aparelhos de ar-condicionado, com a instalação. Proposta até vinte e quatro de dezembro.',
'n3':'E a instalação tem item próprio no edital: novecentos e trinta e cinco mil reais só em serviço.',
'n4':'Na Profissio Licíte, você digita o CNPJ e vê as licitações abertas pro que a sua empresa vende.',
'n5':'Digita o CNPJ da sua empresa e descubra as licitações abertas pra ela. Teste grátis, sem cartão, pra quem começa até trinta e um de dezembro.'}
L=list(F)
for k in sys.argv[1:] or L:
    i=L.index(k); b={'text':F[k],'model_id':'eleven_multilingual_v2','voice_settings':{'stability':0.45,'similarity_boost':0.8,'style':0.35,'speed':1.12}}
    if i>0: b['previous_text']=F[L[i-1]]
    r=urllib.request.Request(f'https://api.elevenlabs.io/v1/text-to-speech/{V}?output_format=mp3_44100_128',json.dumps(b).encode(),{'xi-api-key':G.EK,'Content-Type':'application/json'})
    open(f'audio/{k}.mp3','wb').write(urllib.request.urlopen(r,timeout=120).read())
    s=json.loads(G.mp('https://api.elevenlabs.io/v1/speech-to-text',[('model_id','scribe_v1'),('language_code','pt'),('timestamps_granularity','word')],f'audio/{k}.mp3','file'))
    w=[x for x in s['words'] if x['type']=='word']; json.dump(w,open(f'audio/{k}.json','w'),ensure_ascii=False); print(k,round(w[-1]['end'],2),s['text'])
