#!/usr/bin/env python3
"""Por Dentro da Licitação #7: plano de contratações anual. Gerador da peça (HyperFrames)."""
SEG = {
"01": "Existe uma lista com o que a prefeitura pretende comprar no ano que vem. Ela é pública, sai meses antes do edital, e muita empresa nem sabe que existe.",
"02": "Um exemplo real. Em maio de dois mil e vinte e seis, o fundo de educação de Porto Belo, em Santa Catarina, publicou a lista de dois mil e vinte e sete: cento e onze itens, quase quarenta e três milhões de reais.",
"03": "Um desses itens: uniforme, mochila e kit, cinco milhões. Em dezembro, abriu o pregão dos uniformes: mais de quatro milhões e duzentos mil reais.",
"04": "Quem leu a lista em maio teve quase sete meses pra se preparar. Quem esperou o edital teve menos de um mês.",
"05": "Essa lista tem nome: plano de contratações anual. Cada setor diz o que vai precisar: a escola, o posto de saúde, a garagem. A área de compras junta tudo num plano só.",
"06": "No governo federal, o plano precisa estar aprovado até a metade de maio do ano anterior. Estados e municípios seguem a regra de cada um.",
"07": "Ô, pausa rapidinha. Deixa o like e segue a Licíte pra ver onde achar essa lista. Bora continuar.",
"08": "Quando o plano é feito, a lei manda publicar na internet. E o portal nacional de contratações, o PNCP, tem uma área só pra isso.",
"09": "Cada linha mostra três coisas: o que pretendem comprar, quanto pretendem gastar e a data desejada.",
"10": "Agora, cuidado: plano não é edital. É intenção. O item pode mudar de valor, atrasar ou nem sair do papel. E nem todo município faz o plano, porque a lei permite, mas não obriga.",
"11": "Então usa a lista pra três coisas: ver quem compra o que você vende, colocar as certidões em dia e planejar estoque e caixa.",
"12": "Aí, quando o edital sair, você não começa do zero. Começa conferindo as regras.",
"13": "Na Licíte, você digita o CNPJ da empresa. E aí vê as licitações que já estão abertas pra ela. Agora me conta: o que você vende tá no plano da sua cidade?",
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
p.hud_set("", 0, fmt="int", cor="fixa"); p.hud_js('tl.set("#hud-wrap", { opacity: 0 }, 0.3);')
S_ = "plano"
def corte(t, pos, look, fov=46, mv=(0.06, 0, -0.12), s=S_, w=0.5): cam(t, s, pos, look, fov, mv=mv); sfx(t, "whoosh", w)
def vai(t, pos, look, fov=46, dur=1.2, mv=(0, 0, -0.08)): cam(t, S_, pos, look, fov, cut=False, dur=dur, mv=mv)
LISTA = ((0.5, 4.0, 14.6), (0, 5.2, 0)); PORTAL = ((120.3, 5.0, 19.5), (120, 6.6, 0))

# ======================= 01: existe uma lista
cam(0.0, "cidade", (0, 9.0, 30.0), (0, 4.0, 0.0), 46, mv=(0, -0.05, -0.5)); sfx(0.05, "chord", 0.8); E("caixas", -1)
cap(0.4, "Existe uma lista com o que", "a prefeitura vai comprar")
corte(at("01", "prefeitura") - 0.1, *LISTA, mv=(0, 0, -0.12)); E("lista", at("01", "prefeitura") - 0.1); [sfx(at("01", "prefeitura") + 0.35 * k, "pop_soft", 0.35) for k in range(1, 8, 2)]
cap(at("01", "pública"), "Ela é pública e sai", "meses antes do edital")
vai(at("01", "muita") - 0.1, (0.3, 4.6, 11.2), (0, 5.2, 0), dur=1.6); cap(at("01", "muita"), "Muita empresa nem", "sabe que existe")

# ======================= 02: o exemplo real
corte(st("02") - 0.15, (-0.5, 4.0, 14.6), (0, 5.2, 0), mv=(0.05, 0, -0.12)); E("real", st("02") - 0.15)
cap(at("02", "exemplo"), "Um exemplo real:", "Porto Belo/SC")
corte(at("02", "educação") + 0.5, (0.9, 5.4, 11.8), (0, 5.4, 0), mv=(-0.06, -0.02, -0.04), w=0.35)
cap(at("02", "publicou"), "Em maio, saiu a lista", "de compras de 2027")
corte(at("02", "cento") - 0.15, (-0.5, 3.4, 11.8), (0, 5.4, 0), mv=(0.05, 0, -0.03), w=0.35)
E("q111", at("02", "cento")); sfx(at("02", "cento"), "register", 0.5); E("v43", at("02", "quase")); sfx(at("02", "quase"), "levelup", 0.5)
cap(at("02", "cento"), "111 itens", "R$ 42,8 milhões")

# ======================= 03: do plano ao pregao
corte(st("03") - 0.15, (0.7, 6.4, 11.8), (0, 5.4, 0), mv=(-0.05, 0, -0.03)); E("hl", at("03", "uniforme")); sfx(at("03", "uniforme"), "register", 0.55)
cap(at("03", "desses"), "Uniforme, mochila e kit:", "R$ 5 milhões no plano")
tE = at("03", "dezembro"); vai(tE - 0.5, (6.9, 4.0, 14.6), (6.4, 5.2, 0), dur=0.9); sfx(tE - 0.5, "whoosh", 0.5); E("edital", tE - 0.35); sfx(tE - 0.1, "levelup", 0.5)
cap(tE, "Em dezembro, abriu", "o pregão dos uniformes")
corte(at("03", "mais") - 0.1, (5.8, 3.6, 11.8), (6.4, 5.4, 0), mv=(0.06, 0, -0.03), w=0.35); sfx(at("03", "quatro"), "coins", 0.4)
cap(at("03", "mais"), "R$ 4,27 milhões", "")

# ======================= 04: a corrida
corte(st("04") - 0.15, (30, 7.6, 17.0), (30, 3.6, -6.0), 50, mv=(0, 0, -0.1)); E("tag_a", at("04", "leu") - 0.1); sfx(at("04", "leu"), "pop_low", 0.5)
E("corre_a", at("04", "lista")); E("para_a", at("04", "preparar") + 0.3); [E("ck%d" % (k + 1), at("04", "lista") + 0.55 + 0.6 * k) for k in range(3)]; [sfx(at("04", "lista") + 0.55 + 0.6 * k, "pop_soft", 0.4) for k in range(3)]
cap(at("04", "leu"), "Quem leu a lista em maio", "")
sfx(at("04", "quase"), "levelup", 0.5); cap(at("04", "teve"), "teve quase 7 meses", "pra se preparar")
E("tag_b", at("04", "esperou") - 0.1); sfx(at("04", "esperou"), "pop_low", 0.5); E("abre", at("04", "edital")); sfx(at("04", "edital"), "gate", 0.6); E("corre_b", at("04", "edital") + 0.1); sfx(at("04", "menos"), "error_click", 0.6)
vai(at("04", "esperou") - 0.3, (31.2, 6.6, 15.0), (30.4, 3.8, -6.0), 50, dur=1.4)
cap(at("04", "esperou"), "Quem esperou o edital", "teve menos de 1 mês")

# ======================= 05: o nome e os setores
corte(st("05") - 0.15, (60, 8.4, 20.5), (60, 3.6, 0), 50, mv=(0, -0.04, -0.12)); [E("s%d" % k, at("05", w)) for k, w in enumerate(("escola", "posto", "garagem"))]
E("s0", at("05", "nome")); E("s1", at("05", "plano")); E("s2", at("05", "contratações")); [sfx(at("05", w), "pop_low", 0.45) for w in ("nome", "plano", "contratações")]
cap(at("05", "essa"), "Plano de", "contratações anual")
cap(at("05", "cada"), "Cada setor diz", "o que vai precisar"); corte(at("05", "cada") - 0.1, (58.6, 6.0, 17.0), (60, 3.6, 0), 50, mv=(0.14, 0, -0.06), w=0.35)
corte(at("05", "compras") - 0.75, (60.6, 5.2, 13.0), (60, 4.3, 3.0), 46, mv=(-0.05, 0, -0.08), w=0.4); E("junta", at("05", "junta") - 0.35); sfx(at("05", "junta") + 0.2, "levelup", 0.5)
cap(at("05", "compras") - 0.6, "A área de compras", "junta tudo num plano só")

# ======================= 06: maio
corte(st("06") - 0.15, (90.4, 5.2, 19.0), (90, 6.0, 0), mv=(-0.05, 0, -0.12)); E("maio", at("06", "governo")); [sfx(at("06", "governo") + 0.07 * k, "pop_soft", 0.25) for k in range(0, 15, 5)]
cap(at("06", "governo"), "No governo federal,", "aprovado até 15 de maio"); E("aprov", at("06", "aprovado")); sfx(at("06", "aprovado"), "stamp", 0.8)
chip("d1", at("06", "aprovado"), at("06", "estados") - 0.2, "Decreto 10.947/2022, art. 12", 470, 1650, "mag")
tR = at("06", "estados") - 0.12; corte(tR, (172.0, 6.4, 15.5), (174.6, 3.2, -1.0), 48, mv=(0.2, 0, -0.1)); E("mun", tR); [sfx(tR + 0.1 * k, "pop_soft", 0.35) for k in range(4)]
cap(at("06", "estados"), "Estados e municípios:", "cada um com a sua regra")

# ======================= 07: pausa
p.pausa("07", fim="Bora")

# ======================= 08: onde achar
corte(st("08") - 0.15, (119.4, 5.4, 21.0), (120, 6.6, 0), mv=(0.08, 0, -0.16)); cap(at("08", "quando"), "Quando o plano é feito,", "a lei manda publicar")
chip("l1", at("08", "lei"), at("08", "portal") - 0.2, "Lei 14.133, art. 12, § 1º", 520, 1650, "mag")
vai(at("08", "portal") - 0.2, (120, 5.6, 17.5), (120, 6.4, 0), dur=1.2); cap(at("08", "portal"), "No PNCP, o portal", "nacional de contratações")
E("planos", at("08", "área")); sfx(at("08", "área"), "register", 0.55); corte(at("08", "área") - 0.12, (121.6, 3.4, 16.6), (120, 6.7, 0), mv=(-0.1, 0, -0.03), w=0.35); cap(at("08", "área"), "Tem uma área", "só pra isso")

# ======================= 09: o que cada linha mostra
corte(st("09") - 0.15, *PORTAL, mv=(0, 0, -0.14)); E("item", st("09") - 0.15); cap(at("09", "cada"), "Cada linha mostra", "três coisas")
vai(at("09", "comprar") - 0.7, (120, 5.6, 18.0), (120, 6.6, 0), dur=1.4)
for k, (w, a) in enumerate((("comprar", "O que pretendem comprar"), ("quanto", "Quanto pretendem gastar"), ("data", "A data desejada"))): E("c%d" % (k + 1), at("09", w) - (0.5 if k == 0 else 0)); sfx(at("09", w) - (0.5 if k == 0 else 0), "register", 0.5)

# ======================= 10: plano nao e edital
corte(st("10") - 0.15, (150.3, 4.4, 19.0), (150, 5.0, 0), mv=(0, 0, -0.14)); E("fP", st("10") - 0.25); E("fE", at("10", "edital") - 0.35); E("dif", at("10", "não") - 0.05); sfx(at("10", "agora") + 0.1, "pop_low", 0.5); sfx(at("10", "edital") - 0.35, "pop_low", 0.5); sfx(at("10", "não"), "error_click", 0.55)
cap(at("10", "agora"), "Cuidado:", "plano não é edital"); cap(at("10", "intenção") - 0.3, "É intenção", "")
E("so_plano", at("10", "item") - 0.15); corte(at("10", "item") - 0.15, (147.2, 3.8, 12.4), (147.85, 4.7, 0), mv=(0.08, 0, -0.06), w=0.35)
for k, w in enumerate(("valor", "atrasar", "nem")): E("r%d" % (k + 1), at("10", w) - (0.35 if k == 0 else 0)); sfx(at("10", w) - (0.35 if k == 0 else 0), "pop_low", 0.5)
cap(at("10", "item"), "Pode mudar, atrasar", "ou nem sair do papel")
tM = at("10", "município") - 0.5; corte(tM, (175, 10.5, 15.0), (175, 2.0, -1.5), 48, mv=(0, -0.08, -0.12)); E("mun_d", tM + 0.6); [sfx(tM + 0.6 + 0.15 * k, "pop_soft", 0.35) for k in range(4)]
cap(tM, "Nem todo município", "faz o plano"); cap(at("10", "permite") - 0.3, "A lei permite,", "mas não obriga")
chip("l2", at("10", "permite") - 0.3, st("11") - 0.3, "Lei 14.133, art. 12, VII", 540, 1650, "mag")

# ======================= 11: tres usos
corte(st("11") - 0.15, (205, 3.9, 17.8), (205, 4.6, -1.0), mv=(0, 0, -0.14)); cap(at("11", "então"), "Usa a lista pra", "três coisas")
for k, w in enumerate(("compra", "certidões", "estoque")): E("f%d" % (k + 1), at("11", w)); sfx(at("11", w), "register", 0.5)
vai(at("11", "certidões") - 0.2, (205.4, 3.7, 15.6), (205, 4.2, -1.0), dur=1.4)

# ======================= 12: quando o edital sair
tP = st("12") - 0.15; corte(tP, (28.6, 4.6, 2.4), (29.6, 4.9, -11.0), 50, mv=(0.08, 0, -0.18)); E("fim_corrida", tP); E("passa", at("12", "começa")); sfx(at("12", "edital"), "gate", 0.5)
cap(at("12", "edital") - 0.3, "Quando o edital sair,", "você não começa do zero"); cap(at("12", "começa", 2), "Começa conferindo", "as regras")

# ======================= 13: a Licit e o fecho
cam(st("13") - 0.2, "escritorio", (0.9, 2.75, 3.8), (-0.3, 2.2, -3), 50, mv=(0, -0.02, -0.1)); sfx(st("13") - 0.2, "whoosh", 0.6)
cap(at("13", "licíte"), "Digita o CNPJ e vê", "o que já está aberto")
k0, k1 = at("13", "licíte"), at("13", "agora") + 0.1
OP = [("Uniformes escolares", "Porto Belo/SC · até 06/01", "R$ 4,27 mi"), ("Kits de uniforme escolar", "Cruzeiro/SP · até 15/01", "R$ 2,83 mi"), ("Uniformes e calçados", "Rio Branco do Sul/PR · até 14/01", "R$ 2,03 mi")]
linhas = "".join(f'<div class="ln" id="hl{i}"><div class="tx"><b>{a}</b><span>{b}</span></div><div class="st ok">{s_}</div></div>' for i, (a, b, s_) in enumerate(OP))
p.card(f"""  #prod {{ position:absolute; left:100px; width:880px; top:1090px; border-radius:34px; background:#F4F6F9; box-shadow:0 22px 70px rgba(0,0,0,0.45); overflow:hidden; }}
  #prod .top {{ display:flex; align-items:center; gap:18px; padding:20px 30px; background:{FLO}; }}
  #prod .top img {{ height:44px; }} #prod .top span {{ color:#B8C5BC; font-size:28px; font-weight:500; }}
  #prod .corpo {{ padding:8px 28px 4px; }}
  #prod .ln {{ display:flex; align-items:center; justify-content:space-between; gap:16px; padding:16px 0; border-bottom:2px solid #E2E7E3; }}
  #prod .tx {{ display:flex; flex-direction:column; gap:4px; }} #prod .tx b {{ font-size:32px; font-weight:600; color:#101218; }} #prod .tx span {{ font-size:28px; color:#59616E; }}
  #prod .st {{ font-size:28px; font-weight:600; padding:6px 16px 8px; border-radius:16px; white-space:nowrap; }}
  #prod .st.ok {{ color:{FLO}; background:#E1F4D4; }}
  #lista {{ position:relative; min-height:350px; }} #lista .sk {{ height:56px; margin:24px 0 0; border-radius:16px; background:#E3E8E5; }} #lns {{ position:absolute; left:0; right:0; top:0; }}
  #cnpj {{ margin:18px 0 6px; height:78px; border:4px solid #243D32; border-radius:20px; background:#fff; padding:0 26px; line-height:70px; font-size:38px; font-weight:600; color:#101218; }}
  #prod .ilu {{ color:#59616E; font-size:28px; text-align:right; padding:8px 30px 20px; }}""",
f"""  <div id="prod" class="clip" data-start="{round(k0,3)}" data-duration="{round(k1-k0,3)}" data-track-index="2">
    <div class="top"><img src="assets/logo_wordmark.png" alt=""><span>Licitações abertas</span></div>
    <div class="corpo"><div id="cnpj"><span id="cnpj-t"></span></div><div id="lista"><div class="sk"></div><div class="sk"></div><div class="sk"></div><div id="lns">{linhas}</div></div></div>
    <div class="ilu">Fonte: PNCP, 22/12/2026</div></div>""",
f"""  tl.fromTo("#prod", {{ opacity: 0, y: 70 }}, {{ opacity: 1, y: 0, duration: 0.45, ease: "power3.out" }}, {round(k0,3)});
  tl.to("#lista .sk", {{ opacity: 0, duration: 0.15 }}, {round(at("13","vê") - 0.15,3)});
  const cn = {{ n: 0 }}, CN = "12.345.678/0001-90"; tl.to(cn, {{ n: 18, duration: 1.7, ease: "none", onUpdate: function () {{ document.querySelector("#cnpj-t").textContent = CN.slice(0, Math.round(cn.n)); }} }}, {round(at("13","digita"),3)});
  tl.fromTo("#prod .ln", {{ opacity: 0, x: -24 }}, {{ opacity: 1, x: 0, duration: 0.3, stagger: 0.25, ease: "power2.out" }}, {round(at("13","vê") - 0.1,3)});
  tl.fromTo("#prod .st", {{ scale: 1 }}, {{ scale: 1.12, duration: 0.25, yoyo: true, repeat: 3, ease: "sine.inOut", stagger: 0.1 }}, {round(at('13','abertas'),3)});
  tl.to("#prod", {{ opacity: 0, y: 40, duration: 0.4 }}, {round(k1-0.4,3)});""")
p.hud_js(f'tl.to("#hud-logo", {{ opacity: 0, duration: 0.2 }}, {round(k0,3)}); tl.to("#hud-logo", {{ opacity: 0.96, duration: 0.3 }}, {round(k1,3)});')
[sfx(at("13", "vê") - 0.1 + 0.25 * i, "pop_soft", 0.45) for i in range(len(OP))]
corte(at("13", "agora") - 0.1, (0.4, 4.4, 15.4), (0, 5.2, 0), mv=(0, 0, -0.12))
cap(at("13", "agora"), "O que você vende tá no", "plano da sua cidade?")
p.endcard(at("13", "plano") + 0.5, sub="Teste grátis, sem cartão, até 31/dez")

for a, b in [(at('01','muita') + 0.4, st('02') - 0.2), (at('02','educação') + 0.45, st('03') + 0.0), (st('03'), at('03','dezembro') - 0.4), (at('03','mais') - 0.1, st('04') - 0.2)]:
    p.hud_js(f'tl.to("#hud-logo", {{ opacity: 0, duration: 0.15 }}, {round(a,3)}); tl.to("#hud-logo", {{ opacity: 0.96, duration: 0.2 }}, {round(b,3)});')

p.diorama(expr=[[0, "foco"], [st("13"), "alivio"]], prot_modo=[[0, 0]])
p.diorama(cam3=sorted(C3, key=lambda k: k[0]), torre_foco=sorted(FOCO))
p.cena("plano", extras=["kit3d.js"])
p.write()
