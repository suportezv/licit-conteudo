# tomadas das falas com o nome da marca da quinzena 2, medidas pelo motor de marca.py. uso: marca2.py ; instala: marca2.py i peca fala tomada
import sys,shutil,json,marca as K
FR={'norma07':('norma','t6','Na Profício Licíti, você vê as licitações abertas pra sua empresa, com o prazo de cada uma.'),
'norma08':('norma','t6','Na Profício Licíti, cada exigência aparece com a página do edital, e cada documento, com a validade.'),
'emp03':('rafael','t7','Por isso agora a gente olha antes na Profício Licíti: o prazo da obra, se pede garantia e se tem visita.'),
'emp04':('lu','t7','Agora os documentos ficam na Profício Licíti, com a validade de cada um. Qualquer pessoa da equipe acha.')}
if sys.argv[1:2]==['i']:
    _,_,p,i=sys.argv; v,k,_=FR[p]; s=f'{K.A}/tom/{p}_{i}.mp3'; shutil.copy(s,f'{p}/omni/{k}_norma.mp3'); t,w=K.M.stt(s); json.dump(w,open(f'{p}/omni/{k}.json','w'),ensure_ascii=False); print(p,k,t); raise SystemExit
import os; os.makedirs(K.A+'/tom',exist_ok=True); V=K.M.voz_id; K.M.voz_id=lambda n:V(FR[n][0] if n in FR else n); K.FR.update({p:x[2] for p,x in FR.items()})
def um(a):
    for n in range(5):
        try: return K.um(a)
        except Exception as e: err=e; __import__('time').sleep(5*(n+1))
    return a,repr(err)
with K.ThreadPoolExecutor(2) as ex:
    for r in ex.map(um,[(p,i) for p in FR for i in range(5)]): print(*r,flush=True)
