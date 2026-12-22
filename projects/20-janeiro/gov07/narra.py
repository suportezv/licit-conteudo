# O governo compra isso #7: camisetas em Dolcinopolis/SP (PNCP 48318182000170-1-000029/2026). n5 e n6 vem do gov05.
import sys,json,urllib.request
sys.path.insert(0,'../../10-ads-dezembro/storyboard-r1'); import gera_omni as G
V='wHnxjlY53t8X9Oi14Awz'
F={'n1':'Você faz camiseta personalizada? Então essa compra é pra empresa do seu tamanho.',
'n2':'Dolcinópolis, no interior de São Paulo, vai comprar camiseta, camisa polo e uniforme de esporte. Cento e um mil reais. Proposta até vinte de janeiro.',
'n3':'São treze itens, e dá pra disputar um só. Trezentas e sessenta polos: quase vinte e dois mil reais. Cento e trinta meiões: dois mil e quatrocentos.',
'n4':'Eles pedem um atestado de que você já fez esse serviço, sem quantidade mínima. E uma amostra, em cinco dias úteis.'}
L=list(F)
for k in sys.argv[1:] or L:
    i=L.index(k); b={'text':F[k],'model_id':'eleven_multilingual_v2','voice_settings':{'stability':0.45,'similarity_boost':0.8,'style':0.35,'speed':1.12}}
    if i>0: b['previous_text']=F[L[i-1]]
    r=urllib.request.Request(f'https://api.elevenlabs.io/v1/text-to-speech/{V}?output_format=mp3_44100_128',json.dumps(b).encode(),{'xi-api-key':G.EK,'Content-Type':'application/json'})
    open(f'audio/{k}.mp3','wb').write(urllib.request.urlopen(r,timeout=120).read())
    s=json.loads(G.mp('https://api.elevenlabs.io/v1/speech-to-text',[('model_id','scribe_v1'),('language_code','pt'),('timestamps_granularity','word')],f'audio/{k}.mp3','file'))
    w=[x for x in s['words'] if x['type']=='word']; json.dump(w,open(f'audio/{k}.json','w'),ensure_ascii=False); print(k,round(w[-1]['end'],2),s['text'])
