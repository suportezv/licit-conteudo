"""Escolhe a tomada, apara o silencio, amacia (corte acima de 7 kHz), nivela e grava <nome>.mp3 + pico.json (instante do ataque)."""
import subprocess,numpy as np,json,soundfile as sf,librosa
from scipy.signal import butter,sosfilt
ESC={'toque':1,'clique':1,'teclas':2,'nota':3,'fecho':2,'carimbo':2}; SR=44100; J={}
def ld(p): return librosa.load(p,sr=SR,mono=True)[0]
for n,i in ESC.items():
    x=ld(f'bruto/{n}{i}.mp3'); x=sosfilt(butter(2,{'ar':220,'papel':200}.get(n,60),'hp',fs=SR,output='sos'),x); x=sosfilt(butter(2,7000 if n=='teclas' else 4200 if n=='clique' else 5200,'lp',fs=SR,output='sos'),x)
    e=np.convolve(np.abs(x),np.ones(220)/220,'same'); a=np.where(e>e.max()*0.06)[0]; x=x[max(0,a[0]-90):min(len(x),a[-1]+2200)]
    x[:90]*=np.linspace(0,1,90); m=min(2200,len(x)//3); x[-m:]*=np.linspace(1,0,m)**2
    w=int(.1*SR); y=np.pad(x,(0,max(0,w-len(x)))); r=np.sqrt(np.convolve(y**2,np.ones(w)/w,'valid').max()); x*=10**(-23/20)/r; x=np.clip(x,-.98,.98)
    e=np.convolve(np.abs(x),np.ones(220)/220,'same'); J[n]=round(float(np.where(e>e.max()*0.7)[0][0]/SR),3)
    sf.write(f'{n}.wav',x,SR); print(n,i,'dur',round(len(x)/SR,2),'pico',J[n],'max',round(float(np.abs(x).max()),2))
x=ld('nota.wav')
for n,k in(('nota_mi',4),('nota_sol',7)): sf.write(f'{n}.wav',librosa.effects.pitch_shift(x,sr=SR,n_steps=k),SR); J[n]=J['nota']   # terca e quinta de Do, o tom das trilhas
x=librosa.effects.pitch_shift(ld('fecho.wav'),sr=SR,n_steps=1); sf.write('fecho.wav',x,SR)   # Sol# menor -> La menor, relativa de Do
# 'ar': sopro sintetizado (ruido com banda que sobe e desce), sem grave e sem chiado
n=int(.6*SR); t=np.linspace(0,1,n); env=np.where(t<.42,np.sin(np.pi*t/.84)**2,np.cos(np.pi*(t-.42)/1.16)**2); z=np.random.default_rng(7).standard_normal(n+4096)
D=librosa.stft(z,n_fft=2048,hop_length=256); fr=librosa.fft_frequencies(sr=SR,n_fft=2048); q=np.linspace(0,1,D.shape[1]); fc=420+900*np.sin(np.pi*q)
D*=np.exp(-((np.log2(np.maximum(fr,20))[:,None]-np.log2(fc)[None])**2)/(2*.75**2)); y=librosa.istft(D,hop_length=256)[:n]*env; w=int(.1*SR); y*=10**(-23/20)/np.sqrt(np.convolve(y**2,np.ones(w)/w,'valid').max()); sf.write('ar.wav',y,SR); J['ar']=.25
# 'papel': cartao que pousa = sopro curto do 'ar' + toque de madeira mais grave (a tomada gerada soava como obturador)
a=ld('ar.wav'); a=librosa.effects.time_stretch(a,rate=2.1)[:int(.29*SR)]; k=librosa.effects.pitch_shift(ld('toque.wav'),sr=SR,n_steps=-4); o=int(.13*SR); x=np.zeros(o+len(k)+400); x[:len(a)]+=a[:len(x)]*.6; x[o:o+len(k)]+=k*.75
x=sosfilt(butter(2,2600,'lp',fs=SR,output='sos'),x); x[-400:]*=np.linspace(1,0,400); sf.write('papel.wav',x,SR); J['papel']=.15
json.dump(J,open('pico.json','w'),indent=1); print(J)
