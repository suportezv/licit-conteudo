#!/usr/bin/env python3
"""Por Dentro da Licitação #6: ata de registro de preços. Gerador da peça (HyperFrames)."""
SEG = {
"01": "Tem licitação em que a prefeitura não compra nada no dia. Ela só registra o preço, e passa o ano inteiro fazendo pedidos. Isso se chama ata de registro de preços.",
"02": "Funciona assim: a prefeitura sabe que vai precisar de papel o ano todo, mas não sabe quanto nem quando. Então ela faz um pregão com a quantidade máxima que pode pedir. Por exemplo, mil caixas de papel.",
"03": "Quem vence assina a ata: um documento com o preço de cada item e o nome do fornecedor. Ela vale por um ano, e pode ser prorrogada por mais um, se o preço continuar vantajoso.",
"04": "E aí chegam os pedidos, conforme a necessidade. Cem caixas em março, cinquenta em junho, sempre pelo preço que está na ata.",
"05": "Agora, o detalhe que pega muita empresa de surpresa: a prefeitura não é obrigada a comprar tudo. A lei diz que o preço registrado é um compromisso de fornecer, mas não obriga a administração a contratar.",
"06": "Você se compromete com mil caixas e pode receber pedido de trezentas. Por isso o preço tem que fechar mesmo com pedido pequeno.",
"07": "Ô, pausa rapidinha. Deixa o like e segue a Licíte pra ver como funciona a carona. Bora continuar.",
"08": "Carona é o nome popular da adesão. Um órgão que não participou da licitação pode pedir pra comprar pela sua ata, com o mesmo preço.",
"09": "Mas ele precisa mostrar que o preço vale a pena, e tanto o órgão que gerencia a ata quanto o fornecedor precisam concordar. Você pode dizer não.",
"10": "E tem limite. Cada órgão que pega carona compra no máximo metade da quantidade registrada de cada item. E, somando todas as caronas, no máximo o dobro.",
"11": "Pra quem fornece, isso muda o jogo: uma licitação vencida pode virar pedido de vários órgãos ao longo do ano. Mas a sua entrega tem que dar conta.",
"12": "Antes de dar o lance, confira três coisas no edital: a quantidade máxima, o prazo de entrega de cada pedido e os locais de entrega.",
"13": "Na Licíte, cada exigência do edital aparece com a página de onde ela veio. E você, já forneceu por ata? Conta aqui.",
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
p.hud_set("CAIXAS PEDIDAS", 0, fmt="int", cor="fixa")
p.hud_js('tl.set("#hud-wrap", { opacity: 0 }, 0.3);')
def corte(t, s, pos, look, fov=44, mv=(0.08, 0, -0.08)): cam(t, s, pos, look, fov, mv=mv); sfx(t, "whoosh", 0.35)
DOC = ((0.6, 3.6, 14.5), (0, 6.0, 0))
MURO = ((20.0, 4.0, 22.0), (20.0, 3.8, 0))

# ======================= 01: a prefeitura so registra o preco
cam(0.0, "cidade", (0, 9.0, 30.0), (0, 4.0, 0.0), 46, mv=(0, -0.05, -0.4)); sfx(0.05, "chord", 0.8)
cap(0.4, "A prefeitura não compra", "nada no dia")
E("caixas", -1)
corte(at("01", "registra") - 0.1, "ata", *DOC, 46, mv=(0, 0, -0.12)); E("ata_doc", at("01", "registra") - 0.1); sfx(at("01", "registra"), "pop_low", 0.6)
E("preco", at("01", "preço")); sfx(at("01", "preço"), "register", 0.5)
cap(at("01", "registra"), "Ela só registra o preço", "e pede o ano inteiro")
cap(at("01", "isso"), "Ata de registro", "de preços")

# ======================= 02: quantidade maxima
cam(st("02") - 0.15, "escritorio", (0.9, 2.75, 3.8), (-0.3, 2.2, -3), 50, mv=(0, -0.02, -0.1)); sfx(st("02") - 0.15, "whoosh", 0.6)
cap(at("02", "Funciona"), "Papel o ano todo,", "mas quanto? quando?")
corte(at("02", "Então") - 0.1, "ata", *DOC, 46, mv=(0, 0, -0.12)); E("qtd", at("02", "quantidade")); sfx(at("02", "quantidade"), "register", 0.5)
cap(at("02", "Então"), "Um pregão com a", "quantidade máxima")
cam(at("02", "exemplo") - 0.15, "ata", (20, 4.2, 21.0), (20, 2.4, 0), 46, mv=(0, 0, -0.2)); sfx(at("02", "exemplo") - 0.15, "whoosh", 0.5)
E("fantasma", at("02", "exemplo") + 0.1); sfx(at("02", "mil"), "levelup", 0.5)
cap(at("02", "exemplo"), "Exemplo: até 1.000", "caixas de papel")

# ======================= 03: assina, vale um ano, +1
cam(st("03") - 0.15, "ata", (0.6, 3.6, 14.5), (0, 6.0, 0), 46, mv=(0, 0, -0.1)); sfx(st("03") - 0.15, "whoosh", 0.6)
E("assina", at("03", "assina")); sfx(at("03", "assina"), "metal_click", 0.4)
cap(at("03", "Quem"), "Quem vence", "assina a ata")
cap(at("03", "documento"), "Preço de cada item e", "o nome do fornecedor")
cam(at("03", "vale") - 0.2, "ata", (0, 9.0, 24.0), (0, 3.2, 2.0), 50, cut=False, dur=1.0)
E("meses", at("03", "vale")); [sfx(at("03", "vale") + 0.12 * k, "pop_soft", 0.3) for k in range(0, 12, 3)]
cap(at("03", "vale"), "Vale por 1 ano", "")
E("mais", at("03", "prorrogada")); sfx(at("03", "prorrogada"), "levelup", 0.6)
cap(at("03", "prorrogada"), "Prorrogável por mais 1,", "se o preço for vantajoso")
chip("a84", at("03", "vale"), st("04") - 0.3, "Lei 14.133, art. 84", 560, 1600, "mag")

# ======================= 04: os pedidos
cam(st("04") - 0.15, "ata", *MURO, 46, mv=(0.06, 0, -0.18)); sfx(st("04") - 0.15, "whoosh", 0.6)
p.hud_show(st("04")); cap(at("04", "chegam"), "Os pedidos chegam", "conforme a necessidade")
E("mar", at("04", "cem")); p.val(at("04", "cem"), 100, 0.6); [sfx(at("04", "cem") + 0.15 * k, "sacks", 0.35) for k in range(2)]
E("jun", at("04", "cinquenta")); p.val(at("04", "cinquenta"), 150, 0.4); sfx(at("04", "cinquenta"), "sacks", 0.35)
cap(at("04", "cem"), "100 em março,", "50 em junho")
cap(at("04", "sempre"), "Sempre pelo preço", "da ata")

# ======================= 05: nao e obrigada a comprar tudo
cam(st("05") - 0.15, "ata", (20, 4.5, 27.0), (20, 6.0, 0), 46, mv=(0, 0, -0.2)); sfx(st("05") - 0.15, "whoosh", 0.6)
cap(at("05", "Agora"), "O detalhe que pega", "muita empresa")
E("nao_obr", at("05", "obrigada")); sfx(at("05", "obrigada"), "pop_low", 0.5)
E("obr_x", at("05", "tudo")); sfx(at("05", "tudo"), "error_click", 0.6)
cap(at("05", "prefeitura"), "Não é obrigada", "a comprar tudo")
E("forn", at("05", "compromisso")); sfx(at("05", "compromisso"), "levelup", 0.5)
cap(at("05", "compromisso"), "É compromisso de fornecer,", "não obrigação de contratar")
chip("a83", at("05", "lei"), st("06") - 0.3, "Lei 14.133, art. 83", 560, 1600, "mag")

# ======================= 06: 300 de 1.000
cam(st("06") - 0.15, "ata", (20, 4.0, 22.0), (20, 3.8, 0), 46, mv=(0, 0, -0.15)); sfx(st("06") - 0.15, "whoosh", 0.6)
cap(at("06", "Você"), "Comprometido com 1.000,", "pedido de 300")
E("p300", at("06", "trezentas")); p.val(at("06", "trezentas"), 300, 0.9); [sfx(at("06", "trezentas") + 0.15 * k, "sacks", 0.35) for k in range(4)]
corte(at("06", "Por") - 0.1, "ata", (0.6, 3.6, 14.5), (0, 6.0, 0), 46, mv=(0, 0, -0.1)); E("preco2", at("06", "Por") - 0.1)
cap(at("06", "Por"), "O preço tem que fechar", "com pedido pequeno")
p.hud_hide(st("07") - 0.2)

# ======================= 07: pausa
p.pausa("07", fim="Bora")

# ======================= 08: carona
CAR = ((44, 12.0, 21.0), (44, 3.0, 1.0))
cam(st("08") - 0.15, "ata", *CAR, 50, mv=(0, -0.05, -0.2)); sfx(st("08") - 0.15, "whoosh", 0.6)
cap(at("08", "Carona"), "Carona é o nome", "popular da adesão")
E("orgaos", at("08", "órgão")); [sfx(at("08", "órgão") + 0.2 * k, "pop_low", 0.45) for k in range(3)]
cap(at("08", "órgão"), "Um órgão que não participou", "compra pela sua ata")
E("carona", at("08", "pedir")); sfx(at("08", "pedir"), "levelup", 0.5)
cap(at("08", "mesmo"), "Com o mesmo", "preço")

# ======================= 09: precisa justificar e os dois concordam
cam(st("09") - 0.15, "ata", (48.6, 9.5, 13.0), (48.6, 5.6, -1.0), 46, mv=(-0.1, 0, -0.1)); sfx(st("09") - 0.15, "whoosh", 0.6)
E("just", at("09", "mostrar")); sfx(at("09", "mostrar"), "pop_low", 0.5)
cap(at("09", "Mas"), "Ele precisa mostrar", "que o preço vale a pena")
cam(at("09", "tanto") - 0.15, "ata", (41.5, 5.5, 15.0), (41.5, 4.2, -1.0), 48, mv=(0, 0, -0.1)); sfx(at("09", "tanto") - 0.15, "whoosh", 0.5)
E("okG", at("09", "gerencia")); sfx(at("09", "gerencia"), "register", 0.5)
E("okF", at("09", "fornecedor")); sfx(at("09", "fornecedor"), "register", 0.5)
cap(at("09", "tanto"), "Gerenciador e fornecedor", "precisam concordar")
E("pode_nao", at("09", "dizer")); cap(at("09", "Você"), "Você pode", "dizer não")
chip("a86", at("09", "mostrar"), st("10") - 0.3, "Lei 14.133, art. 86, § 2º", 520, 1600, "mag")

# ======================= 10: limites
cam(st("10") - 0.15, "ata", (66, 4.5, 27.0), (66, 5.5, 0), 48, mv=(0, 0, -0.15)); sfx(st("10") - 0.15, "whoosh", 0.6)
E("lc0", at("10", "limite")); sfx(at("10", "limite"), "levelup", 0.45)
cap(at("10", "limite"), "E tem limite", "")
E("lc1", at("10", "metade")); sfx(at("10", "metade"), "levelup", 0.55)
cap(at("10", "Cada"), "Cada órgão: no máximo", "metade de cada item")
E("lc2", at("10", "somando")); sfx(at("10", "somando"), "levelup", 0.65)
cap(at("10", "somando"), "Todas as caronas:", "no máximo o dobro")
chip("a86b", at("10", "Cada"), st("11") - 0.3, "Lei 14.133, art. 86, §§ 4º e 5º", 470, 1600, "mag")

# ======================= 11: muda o jogo, mas a entrega tem que dar conta
cam(st("11") - 0.15, "ata", *CAR, 50, mv=(0, -0.05, -0.2)); sfx(st("11") - 0.15, "whoosh", 0.6)
cap(at("11", "Pra"), "Pra quem fornece,", "muda o jogo")
E("entregas", at("11", "licitação")); [sfx(at("11", "licitação") + 0.45 * k, "pop_soft", 0.35) for k in range(0, 9, 2)]
cap(at("11", "licitação"), "Uma licitação vira pedido", "de vários órgãos")
corte(at("11", "mas") - 0.1, "ata", (40.0, 3.6, 10.5), (39.0, 3.4, 0.6), 46, mv=(0.05, 0, -0.08))
cap(at("11", "mas"), "Mas a entrega", "tem que dar conta")

# ======================= 12: checklist do edital
cam(st("12") - 0.15, "ata", (88, 3.6, 17.5), (88, 3.3, -1.0), 46, mv=(0, 0, -0.15)); sfx(st("12") - 0.15, "whoosh", 0.6)
cap(at("12", "Antes"), "Antes do lance,", "três coisas no edital")
E("f1", at("12", "quantidade")); E("f2", at("12", "prazo")); E("f3", at("12", "locais"))
[sfx(at("12", w), "register", 0.5) for w in ("quantidade", "prazo", "locais")]

# ======================= 13: a Licit e o fecho
cam(st("13") - 0.2, "escritorio", (0.9, 2.75, 3.8), (-0.3, 2.2, -3), 50, mv=(0, -0.02, -0.1)); sfx(st("13") - 0.2, "whoosh", 0.6)
cap(at("13", "Na"), "Cada exigência com a", "página de onde veio")
k0, k1 = at("13", "Na"), at("13", "você") + 0.2
OP = [("Quantidade máxima", "1.000 caixas", "Edital, p. 4"), ("Prazo de cada pedido", "10 dias", "Edital, p. 12"), ("Locais de entrega", "3 escolas", "Edital, p. 13")]
linhas = "".join(f'<div class="ln" id="hl{i}"><div class="tx"><b>{a}</b><span>{b}</span></div><div class="st ok">{s_}</div></div>' for i, (a, b, s_) in enumerate(OP))
p.card(f"""  #prod {{ position:absolute; left:100px; width:880px; top:1090px; border-radius:34px; background:#F4F6F9; box-shadow:0 22px 70px rgba(0,0,0,0.45); overflow:hidden; }}
  #prod .top {{ display:flex; align-items:center; gap:18px; padding:20px 30px; background:{FLO}; }}
  #prod .top img {{ height:44px; }} #prod .top span {{ color:#B8C5BC; font-size:28px; font-weight:500; }}
  #prod .corpo {{ padding:8px 28px 4px; }}
  #prod .ln {{ display:flex; align-items:center; justify-content:space-between; gap:16px; padding:16px 0; border-bottom:2px solid #E2E7E3; }}
  #prod .tx {{ display:flex; flex-direction:column; gap:4px; }} #prod .tx b {{ font-size:32px; font-weight:600; color:#101218; }} #prod .tx span {{ font-size:28px; color:#59616E; }}
  #prod .st {{ font-size:28px; font-weight:600; padding:6px 16px 8px; border-radius:16px; white-space:nowrap; }}
  #prod .st.ok {{ color:{FLO}; background:#E1F4D4; }}
  #prod .ilu {{ color:#59616E; font-size:28px; text-align:right; padding:8px 30px 20px; }}""",
f"""  <div id="prod" class="clip" data-start="{round(k0,3)}" data-duration="{round(k1-k0,3)}" data-track-index="2">
    <div class="top"><img src="assets/logo_wordmark.png" alt=""><span>Exigências do edital</span></div>
    <div class="corpo">{linhas}</div>
    <div class="ilu">exemplo ilustrativo</div></div>""",
f"""  tl.fromTo("#prod", {{ opacity: 0, y: 70 }}, {{ opacity: 1, y: 0, duration: 0.45, ease: "power3.out" }}, {round(k0,3)});
  tl.fromTo("#prod .ln", {{ opacity: 0, x: -24 }}, {{ opacity: 1, x: 0, duration: 0.3, stagger: 0.18, ease: "power2.out" }}, {round(k0 + 0.35,3)});
  tl.fromTo("#prod .st", {{ scale: 1 }}, {{ scale: 1.12, duration: 0.25, yoyo: true, repeat: 3, ease: "sine.inOut", stagger: 0.1 }}, {round(at('13','página'),3)});
  tl.to("#prod", {{ opacity: 0, y: 40, duration: 0.4 }}, {round(k1-0.4,3)});""")
p.hud_js(f'tl.to("#hud-logo", {{ opacity: 0, duration: 0.2 }}, {round(k0,3)}); tl.to("#hud-logo", {{ opacity: 0.96, duration: 0.3 }}, {round(k1,3)});')
[sfx(k0 + 0.35 + 0.18 * i, "pop_soft", 0.45) for i in range(3)]
cam(at("13", "você") - 0.15, "ata", (44, 12.0, 23.0), (44, 3.0, 1.0), 50, mv=(0.4, -0.04, -0.25)); sfx(at("13", "você") - 0.15, "whoosh", 0.5)
cap(at("13", "você"), "Já forneceu por ata?", "Conta aqui")
p.endcard(at("13", "Conta") - 0.2, sub="Por Dentro da Licitação")

# ======================= expressoes e cena
p.diorama(expr=[[0, "duvida"], [st("02"), "foco"], [st("13"), "alivio"]], prot_modo=[[0, 0]])
p.diorama(cam3=sorted(C3, key=lambda k: k[0]), torre_foco=sorted(FOCO))
p.cena("ata", extras=["kit3d.js"])
p.write()
