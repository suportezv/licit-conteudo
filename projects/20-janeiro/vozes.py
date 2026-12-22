# Vozes novas por Voice Design: dono da climatizacao (nando) e dona da marcenaria (lu).
import json,base64,urllib.request,os
K=os.environ['ELEVENLABS_API_KEY']
D={'nando':("A 46-year-old Brazilian man, owner of a small air conditioning installation company. Native Brazilian Portuguese from the interior of São Paulo. Warm, slightly husky baritone, laid-back, laughs at himself, talks like telling a story to a neighbour. Natural conversational delivery, not an announcer. Clean studio recording.","Sabe a escola aqui da rua? Trocaram todos os aparelhos de ar-condicionado. E eu só fui saber quando vi o caminhão do concorrente descarregando na porta."),
'lu':("A 38-year-old Brazilian woman, owner of a small furniture workshop. Native Brazilian Portuguese from the southeast. Clear, lively mid-pitched voice, curious and direct, a bit teasing, quick. Natural conversational delivery, not an announcer. Clean studio recording.","Mas ninguém avisa? E foi você que instalou? Eu nem sabia que a prefeitura comprava móvel de marcenaria pequena como a minha, sabia?")}
D.update({'valdir':("A 68-year-old Brazilian man, founder of a small building painting company. Native Brazilian Portuguese from the interior of São Paulo. Deep, dry, slightly raspy older voice, stubborn, few words, affectionate underneath. Natural conversational delivery, not an announcer. Clean studio recording.","Licitação é carta marcada, filha. Já tem dono. Eu nunca precisei abrir um edital pra saber disso. E quem ganhou a última? Me passa os óculos."),
'bia':("A 33-year-old Brazilian woman who runs the office of her father's small painting company. Native Brazilian Portuguese from the southeast. Warm, calm, confident mid-low voice, patient and slightly amused. Natural conversational delivery, not an announcer. Clean studio recording.","O senhor já abriu um edital, pai? Tá tudo escrito aqui, o que pedem, até quando e como escolhem. Também tá publicado, com o nome e o valor.")})
def post(u,b): return json.load(urllib.request.urlopen(urllib.request.Request('https://api.elevenlabs.io/v1/'+u,json.dumps(b).encode(),{'xi-api-key':K,'Content-Type':'application/json'}),timeout=180))
for n,(d,t) in D.items():
    if os.path.exists(f'vozes/{n}.json'): continue
    p=post('text-to-voice/design',{'voice_description':d,'text':t,'model_id':'eleven_multilingual_ttv_v2'})['previews'][0]
    open(f'vozes/{n}.mp3','wb').write(base64.b64decode(p['audio_base_64']))
    v=post('text-to-voice',{'voice_name':f'{n} (Licit)','voice_description':d,'generated_voice_id':p['generated_voice_id']})
    json.dump({'voice_id':v['voice_id'],'descricao':d},open(f'vozes/{n}.json','w'),ensure_ascii=False,indent=1); print(n,v['voice_id'])
