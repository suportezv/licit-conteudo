# Na Licit: narracao do Juliano. uso: narra.py <peca>
import sys,json,os,urllib.request
from concurrent.futures import ThreadPoolExecutor
A=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,A+'/../10-ads-dezembro/storyboard-r1'); import gera_omni as G
V='wHnxjlY53t8X9Oi14Awz'
T={'agenda':{'n1':'Seis licitações na mesma semana. Quem lembra de tudo isso?',
'n2':'Foi assim uma semana de dezembro, numa construtora de São Paulo. Duas sessões na segunda. Depois uma por dia, de terça até sexta.',
'n3':'E na terça ainda vencia a certidão do FGTS. Sozinha, ela afetava vinte e duas licitações.',
'n4':'Se as sessões ficam numa planilha e as certidões em outra, uma não avisa a outra.',
'n5':'Na Profício Licíti, fica tudo na mesma agenda. A data vem do edital. A validade vem do documento. E aparece quanto falta pra cada entrega.',
'n6b':'Você abre a segunda-feira já sabendo o que vem primeiro.'},
'valida':{'n1':'A sua certidão está válida hoje. E no dia da licitação?',
'n2':'Hoje é dia dezenove. A certidão vence dia dois. A sessão é dia quatro. Pra essa licitação, ela não serve.',
'n3':'Quem tem uma licitação só confere isso de cabeça. Quem tem cinco, deixa passar.',
'n4':'Na Profício Licíti, cada documento é comparado com o prazo de cada edital.',
'n5':'Olha essa lista, de um edital de verdade. O FGTS está lá, mas com um aviso: vence antes do envio.',
'n6b':'Aí dá tempo: você tira a certidão nova, põe no lugar, e continua na disputa.'},
'pergunta':{'n1':'Uma certidão vencida me tira da licitação?',
'n2':'Eu fiz essa pergunta pra um edital de verdade: a reforma de um prédio da USP, de cinco milhões e quatrocentos mil reais.',
'n3':'A resposta veio na hora: em regra, sim. Mas esse edital tem uma exceção.',
'n4':'Se a certidão venceu depois da data de recebimento das propostas, ela pode ser atualizada.',
'n5':'E onde isso está escrito? Na página quinze. Eu clico, e o trecho abre grifado.',
'n6b':'São quarenta e oito páginas. Você pergunta, confere na fonte e decide. É assim na Profício Licíti.'},
'aviso':{'n1':'Quem começa até amanhã usa a Profício Licíti de graça, sem cartão. E dá pra fazer três coisas ainda hoje.',
'n2':'Primeira: você digita o CNPJ e vê a lista de licitações abertas pra sua empresa.',
'n3':'Segunda: abre o resumo de um edital, com o valor, o prazo e o que ele exige.',
'n4':'Terceira: pergunta o que ficou em dúvida. Se a certidão venceu, eu ainda posso participar? A resposta vem com a página do edital.',
'n5':'O prazo pra começar assim termina amanhã, dia quinze de janeiro.'},
'aberto':{'n1':'Todo dia aparece licitação nova. A maioria não tem nada a ver com a sua empresa.',
'n2':'Na Profício Licíti, a lista já começa pelo que a sua empresa faz.',
'n3':'Olha a conta de uma construtora de São Paulo. Reforma completa de um prédio do Tribunal de Justiça: quase vinte e sete milhões. Restauro de um parque: trinta e quatro milhões. Obra numa estrada: vinte e oito.',
'n4':'O valor, a cidade e o prazo já estão no cartão.',
'n5':'Interessou? Você abre o resumo do edital e decide: participar ou descartar.'}}
def faz(a):
    p,k,i,L=a; F=T[p]; b={'text':F[k],'model_id':'eleven_multilingual_v2','voice_settings':{'stability':0.45,'similarity_boost':0.8,'style':0.35,'speed':1.1}}
    if i>0: b['previous_text']=F[L[i-1]]
    r=urllib.request.Request(f'https://api.elevenlabs.io/v1/text-to-speech/{V}?output_format=mp3_44100_128',json.dumps(b).encode(),{'xi-api-key':G.EK,'Content-Type':'application/json'})
    o=f'{A}/{p}/audio/{k}'; open(o+'.mp3','wb').write(urllib.request.urlopen(r,timeout=120).read())
    s=json.loads(G.mp('https://api.elevenlabs.io/v1/speech-to-text',[('model_id','scribe_v1'),('language_code','pt'),('timestamps_granularity','word')],o+'.mp3','file'))
    w=[x for x in s['words'] if x['type']=='word']; json.dump(w,open(o+'.json','w'),ensure_ascii=False); return f"{p} {k} {w[-1]['end']:.2f} {s['text']}"
if __name__=="__main__":
  J=[(p,k,i,list(T[p])) for p in T for i,k in enumerate(T[p]) if not sys.argv[1:] or f'{p}/{k}' in sys.argv[1:]]
  with ThreadPoolExecutor(3) as e:
      for r in e.map(faz,J): print(r)
