# Busca compras abertas no PNCP com prazo de proposta a partir de uma data (uso: busca_pncp.py AAAAMMDD-min modalidades...)
import sys,json,urllib.request,time
from concurrent.futures import ThreadPoolExecutor
MIN=sys.argv[1]; MODS=sys.argv[2:] or ['4','6']
U='https://pncp.gov.br/api/consulta/v1/contratacoes/proposta?dataFinal=20270331&codigoModalidadeContratacao={m}&pagina={p}&tamanhoPagina=50'
def pega(a):
    m,p=a
    for t in range(6):
        try: return json.loads(urllib.request.urlopen(U.format(m=m,p=p),timeout=60).read()).get('data',[])
        except Exception as e: time.sleep(5*(t+1))
    return []
out=[]
for m in MODS:
    j={}
    for t in range(6):
        try: j=json.loads(urllib.request.urlopen(U.format(m=m,p=1),timeout=60).read()); break
        except Exception: time.sleep(10*(t+1))
    tot=j.get('totalPaginas',1); print(m,'paginas',tot,flush=True)
    with ThreadPoolExecutor(5) as ex:
        for d in ex.map(pega,[(m,p) for p in range(1,tot+1)]):
            for x in d:
                f=(x.get('dataEncerramentoProposta') or '')[:10].replace('-','')
                if f>=MIN: out.append(dict(m=m,fim=x.get('dataEncerramentoProposta'),valor=x.get('valorTotalEstimado'),obj=x.get('objetoCompra'),orgao=x['orgaoEntidade']['razaoSocial'],cnpj=x['orgaoEntidade']['cnpj'],cidade=x['unidadeOrgao']['municipioNome'],uf=x['unidadeOrgao']['ufSigla'],ano=x['anoCompra'],seq=x['sequencialCompra'],pncp=x.get('numeroControlePNCP'),srp=x.get('srp')))
    print(m,'ok',len(out),flush=True)
json.dump(out,open('pncp/abertas_'+'_'.join(MODS)+'.json','w'),ensure_ascii=False)
print('total',len(out))
