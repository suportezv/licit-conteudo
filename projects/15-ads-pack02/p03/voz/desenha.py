import os,json,base64,urllib.request
os.chdir(os.path.dirname(os.path.abspath(__file__)))
EK=os.environ['ELEVENLABS_API_KEY']
D=("A 58-year-old Brazilian man, public works secretary of a small town in the countryside of Santa Catarina. Native Brazilian Portuguese, southern accent. Warm, slightly husky baritone, plain-spoken and honest, a bit worried, speaks at a natural conversational pace, like talking to a neighbour. Not an announcer. Clean studio recording.")
T="Tenho um milhão e duzentos pra asfaltar três ruas. E estou com medo de dar deserta. Deserta é quando ninguém aparece. Eu publico tudo no portal. Aparece. Eu preciso de você."
def post(u,b):
    r=urllib.request.Request('https://api.elevenlabs.io'+u,json.dumps(b).encode(),{'xi-api-key':EK,'Content-Type':'application/json'})
    return json.load(urllib.request.urlopen(r,timeout=180))
d=post('/v1/text-to-voice/design',{'voice_description':D,'text':T,'model_id':'eleven_ttv_v3'})
ids={}
for l,p in zip('ABC',d['previews']):
    open(f'secretario_voz_{l}.mp3','wb').write(base64.b64decode(p['audio_base_64'])); ids[l]=p['generated_voice_id']
v=post('/v1/text-to-voice',{'voice_name':'Secretario de obras (Licit)','voice_description':D,'generated_voice_id':ids['A']})
json.dump({'voice_id':v['voice_id'],'name':'Secretario de obras (Licit)','origem':'previa A (provisoria)','descricao':D,'previas_geradas':ids},open('VOZ.json','w'),ensure_ascii=False,indent=1)
print('ok',v['voice_id'])
