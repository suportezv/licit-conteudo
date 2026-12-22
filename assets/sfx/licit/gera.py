"""Kit de efeitos da Licit (22/dez/2026), no lugar dos herdados da Profissio.ai.
Direcao: curto, seco, macio, sem apito. Referencia @elevenlabs. uso: gera.py [nome ...]"""
import os,sys,json,time,urllib.request,urllib.error
P={
'toque':('Single very soft muted wooden tap, felt mallet on warm wood block, close mic, dry, short, gentle, low-mid pitch, premium UI sound, no reverb, no beep',0.5),
'papel':('Single soft paper card sliding onto a desk, gentle quick swish, close mic, dry, smooth, subtle foley, no crinkle',0.6),
'ar':('Airy fabric swish passing by, light silk cloth moving quickly through air, soft breathy whoosh, mid frequencies, smooth fade in and out, dry, close mic, no low rumble, no metallic',0.8),
'clique':('Single clean premium mouse click, soft tactile, close mic, dry, very short, no beep',0.5),
'teclas':('Soft quiet laptop keyboard typing, low profile keys, gentle steady fast typing, close mic, dry, warm',2.0),
'nota':('Single warm felt piano note with soft marimba, low-mid register, gentle attack, short decay, intimate, elegant, dry',1.2),
'fecho':('Warm soft low synth pad bloom, gentle swell with felt piano note, elegant brand logo reveal, subtle, calm, no riser, no sparkle',2.2),
'carimbo':('Single rubber stamp pressed firmly on paper on a wooden desk, soft thud, close mic, dry, realistic foley',0.6),
}
for n in sys.argv[1:] or P:
    t,d=P[n]
    for i in (1,2,3):
        b=json.dumps({'text':t,'duration_seconds':d,'prompt_influence':0.6}).encode()
        r=urllib.request.Request('https://api.elevenlabs.io/v1/sound-generation?output_format=mp3_44100_128',b,{'xi-api-key':os.environ['ELEVENLABS_API_KEY'],'Content-Type':'application/json'})
        for k in range(4):
            try: open(f'bruto/{n}{i}.mp3','wb').write(urllib.request.urlopen(r,timeout=60).read()); break
            except urllib.error.HTTPError as e: print(n,i,e.code,e.read()[:160]); time.sleep(4)
