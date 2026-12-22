import os,json,urllib.request,subprocess
from concurrent.futures import ThreadPoolExecutor
H={'Authorization':'Bearer '+os.environ['META_ACCESS_TOKEN']}
S='/tmp/claude-0/s/124912566018/scratchpad/'
r=json.load(urllib.request.urlopen(urllib.request.Request('https://graph.facebook.com/v21.0/17841436095660723/media?fields=media_product_type,timestamp,permalink,media_url&limit=60',headers=H),timeout=40))['data']
os.makedirs(S+'reels',exist_ok=True)
def g(m):
    k=m['timestamp'][:10]+'_'+m['permalink'].split('/')[-2]; p=S+f'reels/{k}.mp4'
    try: urllib.request.urlretrieve(m['media_url'],p); return k,os.path.getsize(p)
    except Exception as e: return k,str(e)[:80]
with ThreadPoolExecutor(6) as e:
    for x in e.map(g,[m for m in r if m['media_product_type']=='REELS']): print(*x)
