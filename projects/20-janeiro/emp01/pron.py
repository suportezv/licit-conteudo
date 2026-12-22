# Regrava a h6 e mede a tonica de "Liciti" (duracao, energia e tom de cada silaba) pelo tempo por letra do TTS
import sys,json,base64,urllib.request,subprocess; sys.path.insert(0,'..'); import motor as M, numpy as np
from concurrent.futures import ThreadPoolExecutor
V=['Licíti','Licíte','Liciti']; SEQ=[(v,i) for v in V for i in range(4 if v!='Liciti' else 1)]
def pcm(p): return np.frombuffer(subprocess.run(['ffmpeg','-nostdin','-v','error','-i',p,'-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout,np.float32)
def f0(x):
    r=[]
    for a in range(0,len(x)-640,160):
        s=x[a:a+640]-x[a:a+640].mean(); c=np.correlate(s,s,'full')[639:]; k=c[53:230]; j=k.argmax()
        if c[0]>0 and k[j]/c[0]>.4: r.append(16000/(j+53))
    return round(float(np.median(r))) if r else 0
def silabas(p,ch,st,en,w):
    t=''.join(ch); i=t.index(w); x=pcm(p); o=[]
    for a,b in ((0,2),(2,4),(4,6)):
        s=x[int(st[i+a]*16000):int(en[i+b-1]*16000)]; o.append((t[i+a:i+b],round(len(s)/16000,2),round(20*np.log10(np.sqrt((s**2).mean())+1e-9),1),f0(s)))
    return o
def um(a):
    v,i=a; b={'text':f'Agora eu coloquei o CNPJ na Profício {v}, e vejo o que tá aberto pra minha empresa.','model_id':'eleven_multilingual_v2','voice_settings':{'stability':.5,'similarity_boost':.8,'style':.2,'speed':1.08}}
    r=urllib.request.Request(f"https://api.elevenlabs.io/v1/text-to-speech/{M.voz_id('nando')}/with-timestamps?output_format=mp3_44100_128",json.dumps(b).encode(),{'xi-api-key':M.G.EK,'Content-Type':'application/json'})
    d=json.load(urllib.request.urlopen(r,timeout=120)); p=f'audio/p_{v}_{i}.mp3'; open(p,'wb').write(base64.b64decode(d['audio_base64'])); al=d['alignment']
    return p,silabas(p,al['characters'],al['character_start_times_seconds'],al['character_end_times_seconds'],v),M.stt(p)[0]
if __name__=='__main__':
    with ThreadPoolExecutor(3) as ex:
        for r in ex.map(um,SEQ): print(*r,sep='\n   ',flush=True)
