# Leitura do Instagram pela Graph API: visualizacoes, alcance e interacoes por peca.
import os,json,urllib.request,urllib.error
from concurrent.futures import ThreadPoolExecutor
H={'Authorization':'Bearer '+os.environ['META_ACCESS_TOKEN']}; B='https://graph.facebook.com/v21.0/'
g=lambda u:json.load(urllib.request.urlopen(urllib.request.Request(B+u,headers=H),timeout=40))
print({k:v for k,v in g('17841436095660723?fields=followers_count,media_count').items()})
M=g('17841436095660723/media?fields=id,media_product_type,timestamp,permalink,caption&limit=60')['data']
def f(m):
    mt='views,reach,likes,comments,saved,shares'+(',ig_reels_avg_watch_time' if m['media_product_type']=='REELS' else '')
    try: r={x['name']:x['values'][0]['value'] for x in g(f"{m['id']}/insights?metric={mt}")['data']}
    except urllib.error.HTTPError as e: r={'erro':e.read().decode()[:120]}
    return m,r
with ThreadPoolExecutor(8) as e:
    for m,r in e.map(f,M): print(m['timestamp'][:10],m['media_product_type'][:4],r,(m.get('caption') or '')[:45].replace('\n',' '))
for h in ('licitardigital','licitacertabr'):
    try:
        d=g(f"17841436095660723?fields=business_discovery.username({h}){{followers_count,media.limit(40){{caption,like_count,comments_count,view_count,media_product_type,timestamp}}}}")['business_discovery']
        print('\n',h,d['followers_count'])
        for x in sorted(d['media']['data'],key=lambda x:-(x.get('view_count') or x.get('like_count') or 0))[:9]: print(x['timestamp'][:10],x['media_product_type'],x.get('view_count'),x.get('like_count'),x.get('comments_count'),(x.get('caption') or '')[:110].replace('\n',' '))
    except urllib.error.HTTPError as e: print(h,e.read().decode()[:200])
