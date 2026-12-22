# Gera cena_plano.js a partir da cena_ata.js do #6: registra a cena, o set "plano" e injeta construcao + animacao.
s=open('../../14-por-dentro-ata/video/cena_ata.js').read().replace('NOVEMBRO','DEZEMBRO')
s=s.replace('window.__CENAS.ata = function','window.__CENAS.plano = function')
s=s.replace('ata: [2150, 0, 0] };','ata: [2150, 0, 0], plano: [2450, 0, 0] };').replace('ata: "arena" };','ata: "arena", plano: "arena" };')
build=open('plano_build.js').read(); anim=open('plano_anim.js').read()
a='  function renderAt(t) {\n    const setA = camAt3(t);'; assert a in s
s=s.replace(a,build+'\n'+a+' for (const n in R) R[n].visible = n === setA;')
b='    const dio = document.getElementById("dio"); if (dio)'; assert b in s
s=s.replace(b,anim+'\n'+b); open('cena_plano.js','w').write(s)
