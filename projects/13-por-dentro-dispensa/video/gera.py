#!/usr/bin/env python3
"""Por Dentro da Licitação #5: dispensa eletrônica. Gerador da peça (HyperFrames)."""
SEG = {
"01": "Nem toda compra pública passa por pregão. Tem uma que abre e fecha em poucos dias, com valor pequeno, e é por ela que muita empresa vende pro governo pela primeira vez: a dispensa eletrônica.",
"02": "Dispensa quer dizer que a lei dispensa a licitação completa. Mas não dispensa a disputa: o órgão publica um aviso e recebe propostas de quem quiser participar.",
"03": "Ela vale para compras de valor baixo. Em dois mil e vinte e seis, até sessenta e cinco mil reais em compras e serviços comuns, e até cento e trinta mil em obras, serviços de engenharia e manutenção de veículos.",
"04": "E esse limite não vale compra por compra. O órgão soma o que gasta com coisas do mesmo ramo no ano inteiro, para ninguém fatiar uma compra grande em várias pequenas.",
"05": "Na prática: a prefeitura precisa de trinta cadeiras para uma escola. Publica o aviso, com o que quer, a quantidade e o prazo de entrega.",
"06": "Esse aviso fica aberto por pelo menos três dias úteis. É pouco tempo: quem não acompanha, nem vê passar.",
"07": "Ô, pausa rapidinha. Deixa o like e segue a Licíte pra ver quem leva as cadeiras. Bora continuar.",
"08": "No dia marcado, abre a fase de lances. Ela dura de seis a dez horas, e cada empresa pode baixar o próprio preço quantas vezes quiser enquanto ela estiver aberta.",
"09": "Fechou, o órgão olha a melhor oferta e pede os documentos só de quem ficou em primeiro. Estava tudo certo? Contrata.",
"10": "Se a primeira não manda os documentos, ou não cumpre o que o aviso pede, o órgão chama a segunda colocada.",
"11": "Por isso a dispensa é uma boa porta de entrada: valor menor, menos papel e decisão rápida. Mas ela é dura com quem demora. Três dias passam rápido.",
"12": "E cada contrato cumprido vira atestado. É ele que abre a porta das licitações maiores depois.",
"13": "Na Licíte, você vê as compras abertas pro que a sua empresa faz, com o prazo de cada uma. E você, já vendeu por dispensa? Conta aqui.",
}

import sys
sys.path.insert(0, "lib")
from hf_licit import Peca, tag, ERRO, FLO, CREME, LAV, MAG, NAVY

p = Peca(SEG, pausa_seg="07")
at, st = p.at, p.start
C3 = []; FOCO = [[0, -1]]
def cam(t, s, pos, look, fov=46, cut=True, mv=(0, 0, 0), dur=1.6): C3.append([round(t, 3), s, *pos, *look, fov, 1 if cut else 0, *mv, dur])
def cap(t, l1, l2=""): p.cap(t, l1, l2)
def sfx(t, n, v=0.9): p.sfx(t, n, v)
def chip(id_, t0, t1, texto, x, y, cls=""): p.card(*tag(id_, round(t0, 3), round(t1, 3), texto, x, y, cls))
E = p.ev
def portao(t, i, dx=0.4, dist=8.6, cut=True, mv=(-0.12, 0.02, -0.18)):
    x = i * 7; cam(t, "trilha", (x + 3.6 + dx, 3.1, dist), (x + 2.6 + dx, 2.0, -3.2), 48, cut=cut, mv=mv)
GERAL = ((-9, 9.5, 15), (15, 1.2, -2.5))
p.hud_set("VALOR DA COMPRA", 18000, fmt="brl", cor="fixa")
p.hud_js('tl.set("#hud-wrap", { opacity: 0 }, 0.3);')


def corte(t, s, pos, look, fov=44, mv=(0.08, 0, -0.08)): cam(t, s, pos, look, fov, mv=mv); sfx(t, "whoosh", 0.35)
p.hud_js('tl.set("#hud-wrap", { opacity: 0 }, 0.3);')

# ======================= 01: nem toda compra passa por pregao
cam(0.0, "cidade", (0, 7.6, 18.5), (0, 0.6, 6.0), 46, mv=(0, -0.05, -0.3)); sfx(0.05, "chord", 0.8)
cap(0.4, "Nem toda compra pública", "passa por pregão")
E("caixas", at("01", "abre")); [sfx(at("01", "abre") + 0.07 * i, "pop_soft", 0.45) for i in (0, 4, 8)]
cap(at("01", "Tem"), "Uma abre e fecha", "em poucos dias")
corte(at("01", "muita") - 0.1, "predio", (0, 6.5, 22), (0, 4.5, 0), 48, mv=(0, 0, -0.3)); E("numeros", at("01", "muita"))
cap(at("01", "muita"), "É por ela que muita empresa", "vende ao governo pela 1ª vez")
cam(at("01", "dispensa") - 0.15, "dispensa", (22, 3.6, 17.0), (22, 2.4, -1), 50, mv=(0, 0, -0.25)); sfx(at("01", "dispensa") - 0.15, "whoosh", 0.6)
E("aviso", at("01", "dispensa")); sfx(at("01", "dispensa"), "stamp", 0.7)
cap(at("01", "dispensa"), "A dispensa", "eletrônica")

# ======================= 02: dispensa a licitacao, nao a disputa
cam(st("02") - 0.15, "escritorio", (0.9, 2.75, 3.8), (-0.3, 2.2, -3), 50, mv=(0, -0.02, -0.1)); sfx(st("02") - 0.15, "whoosh", 0.6)
cap(at("02", "Dispensa"), "A lei dispensa", "a licitação completa")
cam(at("02", "Mas") - 0.1, "arena", (0, 7.5, -4.5), (0, 1.0, 4.5), 62, mv=(0, 0, 0.12)); sfx(at("02", "Mas") - 0.1, "whoosh", 0.5)
cap(at("02", "Mas"), "Mas não dispensa", "a disputa")
E("confere", at("02", "propostas")); [sfx(at("02", "propostas") + 0.15 * k, "pop_soft", 0.4) for k in range(4)]
chip("a75", at("02", "aviso"), st("03") - 0.3, "Lei 14.133, art. 75", 560, 1250, "mag")

# ======================= 03: limites de valor em 2026
cam(st("03") - 0.15, "dispensa", (-1.9, 3.6, 18.0), (-1.9, 3.0, 0), 50, mv=(0.05, 0, -0.2)); sfx(st("03") - 0.15, "whoosh", 0.6)
cap(at("03", "Ela"), "Vale para compras", "de valor baixo")
E("lim1", at("03", "até")); sfx(at("03", "até"), "levelup", 0.5)
cap(at("03", "até"), "Compras e serviços:", "até R$ 65.492")
E("lim2", at("03", "até", 2)); sfx(at("03", "até", 2), "levelup", 0.6)
cap(at("03", "até", 2), "Obras, engenharia e veículos:", "até R$ 130.984")
chip("dec", at("03", "até"), st("04") - 0.3, "Decreto 12.807/2025", 470, 1250, "mag")

# ======================= 04: soma no ano
cam(st("04") - 0.15, "dispensa", (9.9, 3.0, 14.5), (9.9, 2.3, 0), 50, mv=(0, 0, -0.2)); sfx(st("04") - 0.15, "whoosh", 0.6)
cap(at("04", "E"), "O limite não vale", "compra por compra")
E("soma", at("04", "soma")); [sfx(at("04", "soma") + 0.55 * k + 0.4, "sacks", 0.4) for k in range(4)]; sfx(at("04", "soma") + 2.15, "error_click", 0.6)
cap(at("04", "soma"), "Soma o mesmo ramo", "no ano inteiro")
cap(at("04", "fatiar"), "Para ninguém fatiar", "uma compra grande")
chip("a75b", at("04", "soma"), st("05") - 0.3, "Lei 14.133, art. 75, § 1º", 560, 1250, "mag")

# ======================= 05: trinta cadeiras e o aviso
cam(st("05") - 0.15, "dispensa", (22, 5.0, 19.0), (22, 2.0, 2.0), 50, mv=(0, -0.02, -0.3)); sfx(st("05") - 0.15, "whoosh", 0.6)
E("cadeiras", at("05", "precisa")); [sfx(at("05", "precisa") + 0.035 * k, "pop_soft", 0.25) for k in range(0, 30, 5)]
cap(at("05", "prefeitura"), "Exemplo: 30 cadeiras", "para uma escola")
p.hud_show(at("05", "Publica")); sfx(at("05", "Publica"), "register", 0.5)
cap(at("05", "Publica"), "O aviso diz o que quer,", "quanto e quando entregar")
corte(at("05", "quantidade") - 0.1, "dispensa", (22, 3.2, 10.5), (22, 3.0, -1), 46, mv=(0, 0, -0.1))

# ======================= 06: 3 dias uteis
cam(st("06") - 0.15, "dispensa", (22, 9.5, 12.5), (22, 0.6, 2.6), 46, mv=(0, -0.04, -0.15)); sfx(st("06") - 0.15, "whoosh", 0.6)
t3 = at("06", "três"); E("d1", t3); E("d2", t3 + 0.45); E("d3", t3 + 0.9); [sfx(t3 + 0.45 * k, "calendar", 0.5) for k in range(3)]
cap(at("06", "Esse"), "Aberto por pelo menos", "3 dias úteis")
cap(at("06", "pouco"), "Quem não acompanha", "nem vê passar")
chip("a75c", t3, st("07") - 0.3, "Lei 14.133, art. 75, § 3º", 560, 1250, "mag")

# ======================= 07: pausa
p.pausa("07", fim="Bora")

# ======================= 08: fase de lances
L = [(0.3, 4, 17800), (1.2, 1, 17500), (2.0, 3, 17200), (2.9, 6, 16900), (3.7, 2, 16500), (4.6, 5, 16200), (5.4, 1, 15900), (6.3, 3, 15800), (7.1, 2, 15200), (8.0, 1, 14900)]
T8 = st("08"); lances = [[round(T8 + dt, 3), i, v] for dt, i, v in L]
p.diorama(lances=lances, placar_tipo="Dispensa eletrônica", placar_hora="9:00", placar_ini="R$ 18.000", relogio_h=True, relogio_max=360)
[sfx(t, "metal_click", 0.5) for t, i, v in lances]
p.diorama(placar_modo=[[0, 0], [at("08", "lances"), 1], [st("09"), 2]])
p.diorama(relogio=[[at("08", "lances"), 360], [st("09") - 0.2, 0]])
cam(T8 - 0.15, "arena", (0, 8.5, 19), (0, 4.4, -4), 50, mv=(0, -0.12, -0.35)); sfx(T8 - 0.15, "whoosh", 0.6)
cap(at("08", "No"), "No dia marcado", "abre a fase de lances")
corte(at("08", "dura") - 0.1, "arena", (0, 5.2, -2.3), (0, 3.0, -9.5), 50, mv=(0, 0, -0.08))
cap(at("08", "dura"), "De 6 a 10 horas", "")
chip("in67", at("08", "dura"), st("09") - 0.3, "IN SEGES 67/2021", 600, 1250, "mag")
corte(at("08", "cada") - 0.1, "arena", (-2.0, 2.35, 2.5), (-3.25, 1.95, 5.7), 38, mv=(0.03, 0, -0.03))
cap(at("08", "cada"), "Cada empresa baixa o preço", "quantas vezes quiser")
p.tiques(at("08", "dura"), st("09") - 0.2, 0.2)
p.val(at("08", "preço"), 14900, 2.5)

# ======================= 09: documentos so do primeiro
cam(st("09") - 0.15, "podio", (-1.5, 4.0, 18), (0, 2.6, 0), 46, mv=(0.3, 0.02, -0.55)); sfx(st("09") - 0.15, "whoosh", 0.6)
p.diorama(podio_v=["R$ 14.900", "R$ 15.200", "R$ 15.800"])
E("podio", at("09", "olha")); [sfx(at("09", "olha") + 0.25 * k, "pop_low", 0.5) for k in (0, 1, 2)]
cap(at("09", "Fechou"), "Melhor oferta", "na frente")
cam(at("09", "documentos") - 0.1, "habil", (0, 3.2, 6.5), (0, 1.6, 0), 46, mv=(0, 0, -0.15)); sfx(at("09", "documentos") - 0.1, "whoosh", 0.5)
E("certs", at("09", "documentos")); cap(at("09", "documentos"), "Documentos só de quem", "ficou em primeiro")
cap(at("09", "Estava"), "Tudo certo?", "Contrata")
E("carimbo", at("09", "Contrata")); sfx(at("09", "Contrata"), "stamp", 0.8)

# ======================= 10: chama o segundo
cam(st("10") - 0.15, "podio", (0, 4.4, 18), (0, 2.8, 0), 46, mv=(0, 0, -0.25)); sfx(st("10") - 0.15, "whoosh", 0.6)
E("cai", at("10", "primeira")); sfx(at("10", "primeira") + 0.3, "error_click", 0.6)
p.diorama(podio_x=[[at("10", "primeira"), at("10", "chama") + 0.8]])
cap(at("10", "Se"), "A primeira não mandou", "os documentos?")
E("troca", at("10", "chama")); sfx(at("10", "chama"), "levelup", 0.6); p.val(at("10", "chama"), 15200, 0.8)
cap(at("10", "chama"), "O órgão chama", "a segunda colocada")
p.hud_hide(st("11") - 0.2)

# ======================= 11: porta de entrada
cam(st("11") - 0.15, "escritorio", (0.9, 2.75, 3.8), (-0.3, 2.2, -3), 50, mv=(0, -0.02, -0.1)); sfx(st("11") - 0.15, "whoosh", 0.6)
cap(at("11", "Por"), "Uma boa porta", "de entrada")
for k, (w, txt_) in enumerate([("valor", "Valor menor"), ("menos", "Menos papel"), ("decisão", "Decisão rápida")]):
    chip(f"pe{k}", at("11", w), at("11", "Mas") - 0.2, txt_, 330 + 0 * k, 1150 + 120 * k, "mag"); sfx(at("11", w), "pop_soft", 0.5)
corte(at("11", "Mas") - 0.1, "dispensa", (22, 9.5, 12.5), (22, 0.6, 2.6), 46, mv=(0, -0.04, -0.15))
cap(at("11", "Mas"), "Mas é dura", "com quem demora")
cap(at("11", "Três"), "Três dias", "passam rápido")

# ======================= 12: vira atestado
FH = 3.3
cam(st("12") - 0.15, "torre", (0, FH + 2.3, 13.8), (0, FH + 2.55, 0), 52, mv=(0.1, 0.02, -0.2)); FOCO.append([round(st("12") - 0.1, 3), 1]); sfx(st("12") - 0.15, "whoosh", 0.6)
E("t_jur", -1); E("jur_ok", -1); E("t_fis", -1); E("t_eco", -1); E("eco_ok", -1)
cap(at("12", "cada"), "Cada contrato cumprido", "vira atestado")
E("at", at("12", "atestado")); [sfx(at("12", "atestado") + 0.35 * k + 0.3, "pop_soft", 0.5) for k in range(3)]
E("barra", at("12", "atestado") + 0.6); E("t_tec", at("12", "porta") - 0.2); sfx(at("12", "porta") - 0.2, "levelup", 0.6)
cap(at("12", "porta"), "E abre a porta", "das licitações maiores")
corte(at("12", "porta") + 0.6, "torre", (-1.0, FH + 2.0, 4.6), (-2.4, FH + 1.0, 0.6), 44)

# ======================= 13: a Licit e o fecho
cam(st("13") - 0.2, "escritorio", (0.9, 2.75, 3.8), (-0.3, 2.2, -3), 50, mv=(0, -0.02, -0.1)); sfx(st("13") - 0.2, "whoosh", 0.6)
p.diorama(prot_modo=[[0, 0]])
cap(at("13", "Na"), "Na Licit, as compras abertas", "com o prazo de cada uma")
k0, k1 = at("13", "Na"), at("13", "você", 2) + 0.2
OP = [("30 cadeiras escolares", "Dispensa eletrônica", "3 dias úteis", "av"), ("Reforma de escola municipal", "Concorrência eletrônica", "até 21/12", "ok"), ("Manutenção de ar-condicionado", "Pregão eletrônico", "até 18/12", "ok")]
linhas = "".join(f'<div class="ln" id="hl{i}"><div class="tx"><b>{a}</b><span>{b}</span></div><div class="st {c}">{s_}</div></div>' for i, (a, b, s_, c) in enumerate(OP))
p.card(f"""  #prod {{ position:absolute; left:100px; width:880px; top:1090px; border-radius:34px; background:#F4F6F9; box-shadow:0 22px 70px rgba(0,0,0,0.45); overflow:hidden; }}
  #prod .top {{ display:flex; align-items:center; gap:18px; padding:20px 30px; background:{FLO}; }}
  #prod .top img {{ height:44px; }} #prod .top span {{ color:#B8C5BC; font-size:28px; font-weight:500; }}
  #prod .corpo {{ padding:8px 28px 4px; }}
  #prod .ln {{ display:flex; align-items:center; justify-content:space-between; gap:16px; padding:16px 0; border-bottom:2px solid #E2E7E3; }}
  #prod .tx {{ display:flex; flex-direction:column; gap:4px; }} #prod .tx b {{ font-size:32px; font-weight:600; color:#101218; }} #prod .tx span {{ font-size:28px; color:#59616E; }}
  #prod .st {{ font-size:28px; font-weight:600; padding:6px 16px 8px; border-radius:16px; white-space:nowrap; }}
  #prod .st.ok {{ color:{FLO}; background:#E1F4D4; }} #prod .st.av {{ color:#7A4A00; background:#FBE3B4; }}
  #prod .ilu {{ color:#59616E; font-size:28px; text-align:right; padding:8px 30px 20px; }}""",
f"""  <div id="prod" class="clip" data-start="{round(k0,3)}" data-duration="{round(k1-k0,3)}" data-track-index="2">
    <div class="top"><img src="assets/logo_wordmark.png" alt=""><span>Licitações abertas para a sua empresa</span></div>
    <div class="corpo">{linhas}</div>
    <div class="ilu">exemplo ilustrativo</div></div>""",
f"""  tl.fromTo("#prod", {{ opacity: 0, y: 70 }}, {{ opacity: 1, y: 0, duration: 0.45, ease: "power3.out" }}, {round(k0,3)});
  tl.fromTo("#prod .ln", {{ opacity: 0, x: -24 }}, {{ opacity: 1, x: 0, duration: 0.3, stagger: 0.18, ease: "power2.out" }}, {round(k0 + 0.35,3)});
  tl.fromTo("#hl0 .st", {{ scale: 1 }}, {{ scale: 1.12, duration: 0.25, yoyo: true, repeat: 3, ease: "sine.inOut" }}, {round(at('13','prazo'),3)});
  tl.to("#prod", {{ opacity: 0, y: 40, duration: 0.4 }}, {round(k1-0.4,3)});""")
p.hud_js(f'tl.to("#hud-logo", {{ opacity: 0, duration: 0.2 }}, {round(k0,3)}); tl.to("#hud-logo", {{ opacity: 0.96, duration: 0.3 }}, {round(k1,3)});')
[sfx(k0 + 0.35 + 0.18 * i, "pop_soft", 0.45) for i in range(3)]
cam(at("13", "você", 2) - 0.15, "dispensa", (22, 7.0, 21.0), (22, 2.0, 1.0), 52, mv=(0.5, -0.04, -0.25)); sfx(at("13", "você", 2) - 0.15, "whoosh", 0.5)
cap(at("13", "você", 2), "Já vendeu por dispensa?", "Conta aqui")
p.endcard(at("13", "Conta") - 0.2, sub="Por Dentro da Licitação")

# ======================= expressoes e cena
p.diorama(expr=[[0, "duvida"], [st("02"), "foco"], [st("11"), "alivio"], [at("11", "Mas"), "tenso"], [st("13"), "alivio"]])
p.diorama(cam3=sorted(C3, key=lambda k: k[0]), torre_foco=sorted(FOCO))
p.cena("dispensa", extras=["kit3d.js"])
p.write()
