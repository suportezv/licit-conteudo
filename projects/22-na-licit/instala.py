import sys,json,shutil; sys.path.insert(0,'../10-ads-dezembro/storyboard-r1'); import gera_omni as G
for p,k,i in (('pergunta','n1',3),('pergunta','n6b',1),('aberto','n2',1)):
    o=f'{p}/audio/{k}'; shutil.copy(f'tom/{p}_{k}_{i}.mp3',o+'.mp3'); s=json.loads(G.mp('https://api.elevenlabs.io/v1/speech-to-text',[('model_id','scribe_v1'),('language_code','pt'),('timestamps_granularity','word')],o+'.mp3','file')); w=[x for x in s['words'] if x['type']=='word']; json.dump(w,open(o+'.json','w'),ensure_ascii=False); print(p,k,[(x['text'],x['start']) for x in w])
