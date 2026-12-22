// Cena "pregao": Por Dentro da Licitacao #1. Sete cenarios na mesma cena 3D, camera em perspectiva com cortes:
// cidade (prefeitura), predio (sete empresas em corte), escritorio (o protagonista), arena (a sala do pregao com placar
// e relogio), podio (classificacao), raiox (o computador da proposta aberto) e habil (a pasta de habilitacao).
// Tudo e funcao de t (seek deterministico). Usa lib/kit3d.js (window.__KIT) so para utilitarios e arvores.
// Listas genericas (G) vindas do gera.py: ver gera.py, funcao diorama(...).
window.__CENAS = window.__CENAS || {};
window.__CENAS.plano = function (ctx) {
  const { THREE, scene, renderer, EV, G, hemi, key, rim, lin, smooth, lerp, kf, inRanges, clamp01, mulberry32 } = ctx;
  const K = window.__KIT(THREE); const { box, cyl, sph, grp, mesh } = K;
  renderer.toneMapping = THREE.ACESFilmicToneMapping; renderer.toneMappingExposure = 1.05;
  key.shadow.camera.left = -22; key.shadow.camera.right = 22; key.shadow.camera.top = 22; key.shadow.camera.bottom = -22; key.shadow.camera.far = 90; key.shadow.bias = -0.0005; key.shadow.normalBias = 0.03; key.shadow.camera.updateProjectionMatrix(); scene.add(key.target);
  hemi.color.setHex(0xF2FAFF); hemi.groundColor.setHex(0x6E8F7A); rim.color.setHex(0xC8F7A8);

  // ---------- paleta da Licit + cena de dia
  const P = { flo: 0x243D32, flo2: 0x2F5242, gra: 0x101218, gra2: 0x1B2026, lim: 0xA8F27A, sup: 0xF4F6F9, bra: 0xFFFFFF, apo: 0x59616E,
    creme: 0xF3EEE3, pedra: 0xE4DED2, grama: 0x7DC47A, grama2: 0x5FAE66, asfalto: 0x7A7F86, madeira: 0xB98A5A, madeiraEsc: 0x8A6440,
    pele: [0xE8B89A, 0xC98E6B, 0x9C6A4C, 0xF1CBB0], cabelo: [0x2B211B, 0x5A3A22, 0x111111, 0x8A5A2B], erro: 0xFF6B5B, ouro: 0xF2C94C,
    ceuA: "#9FD6F0", ceuB: "#E9F6FB", parede: 0xEFE7DA, parede2: 0xDCE8DF, tela: 0x0E1A14 };
  const FONT = "Sora, sans-serif";
  function mat(c, extra) { return K.mat(c, extra); }
  function basic(c, extra = {}) { return new THREE.MeshBasicMaterial({ color: c, ...extra }); }

  // ---------- texturas de texto (canvas)
  function tex(w, h, draw) { const c = document.createElement("canvas"); c.width = w; c.height = h; const g = c.getContext("2d"); draw(g, w, h); const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; t.userData = { c, g }; return t; }
  function retex(t, draw) { const { c, g } = t.userData; g.clearRect(0, 0, c.width, c.height); draw(g, c.width, c.height); t.needsUpdate = true; }
  function placa(w, h, t, extra = {}) { const m = new THREE.Mesh(new THREE.PlaneGeometry(w, h), new THREE.MeshBasicMaterial({ map: t, transparent: true, toneMapped: false, ...extra })); m.castShadow = false; m.receiveShadow = false; return m; }
  function rr(g, x, y, w, h, r) { g.beginPath(); g.moveTo(x + r, y); g.arcTo(x + w, y, x + w, y + h, r); g.arcTo(x + w, y + h, x, y + h, r); g.arcTo(x, y + h, x, y, r); g.arcTo(x, y, x + w, y, r); g.closePath(); }
  function txt(g, s, x, y, size, cor, peso = 600, al = "center") { g.font = `${peso} ${size}px ${FONT}`; g.fillStyle = cor; g.textAlign = al; g.textBaseline = "middle"; g.fillText(s, x, y); }
  const hex = (n) => "#" + n.toString(16).padStart(6, "0");

  // ---------- fundos por cenario (gradiente de ceu ou de sala)
  function grad(a, b) { return tex(4, 256, (g, w, h) => { const gr = g.createLinearGradient(0, 0, 0, h); gr.addColorStop(0, a); gr.addColorStop(1, b); g.fillStyle = gr; g.fillRect(0, 0, w, h); }); }
  const BG = { ceu: grad(P.ceuA, P.ceuB), arena: grad("#0B0E12", "#1C3329"), sala: grad("#CFE8F2", "#F4F6F9") };

  // ---------- personagem com rosto e expressao (frente = +z)
  function gente(o = {}) {
    const o2 = Object.assign({ camisa: P.bra, calca: P.gra2, pele: P.pele[0], cabelo: P.cabelo[0], gravata: null, longo: false, oculos: false, sem_rosto: false, cor_rosto: null }, o);
    const g = grp(); const pernas = [], bracos = [];
    for (const dx of [-0.12, 0.12]) { const p = grp(dx, 0.88, 0); p.add(box(0.18, 0.88, 0.2, o2.calca, 0, -0.44, 0)); p.add(box(0.2, 0.1, 0.3, 0x2A2420, 0, -0.83, 0.04)); g.add(p); pernas.push(p); }
    g.add(box(0.5, 0.66, 0.28, o2.camisa, 0, 1.22, 0));
    if (o2.gravata) { g.add(box(0.08, 0.42, 0.02, o2.gravata, 0, 1.28, 0.15)); }
    for (const dx of [-1, 1]) { const b = grp(dx * 0.33, 1.5, 0); b.add(box(0.14, 0.62, 0.14, o2.camisa, 0, -0.31, 0)); b.add(box(0.13, 0.14, 0.13, o2.pele, 0, -0.66, 0)); g.add(b); bracos.push(b); }
    const cab = grp(0, 1.82, 0); g.add(cab);
    const rosto = box(0.4, 0.42, 0.36, o2.cor_rosto ?? o2.pele, 0, 0, 0); cab.add(rosto);
    cab.add(box(0.43, 0.12, 0.405, o2.cabelo, 0, 0.225, -0.0075)); cab.add(box(0.415, 0.24, 0.085, o2.cabelo, 0, 0.1, -0.1625));
    if (o2.longo) { cab.add(box(0.445, 0.42, 0.1, o2.cabelo, 0, -0.08, -0.185)); for (const dx of [-0.21, 0.21]) cab.add(box(0.05, 0.36, 0.3, o2.cabelo, dx, -0.04, -0.03)); }
    const olhos = [], sobr = []; let boca = null;
    if (!o2.sem_rosto) {
      for (const dx of [-0.09, 0.09]) { const e = grp(dx, 0.03, 0.181); e.add(box(0.075, 0.075, 0.01, 0xFFFFFF, 0, 0, 0)); const pu = box(0.042, 0.05, 0.012, 0x1A1410, 0, 0, 0.004); e.add(pu); e.userData.pu = pu; cab.add(e); olhos.push(e);
        const s = box(0.1, 0.022, 0.012, o2.cabelo, dx, 0.11, 0.182); cab.add(s); sobr.push(s); }
      boca = box(0.12, 0.03, 0.012, 0x7A2E2E, 0, -0.1, 0.182); cab.add(boca);
      if (o2.oculos) { for (const dx of [-0.09, 0.09]) { const a = new THREE.Mesh(new THREE.TorusGeometry(0.055, 0.009, 6, 14), mat(0x1A1A1A)); a.position.set(dx, 0.03, 0.19); cab.add(a); } cab.add(box(0.06, 0.012, 0.01, 0x1A1A1A, 0, 0.04, 0.19)); }
    }
    g.traverse(m => { if (m.isMesh) { m.castShadow = true; m.receiveShadow = true; } });
    g.userData = { pernas, bracos, cab, olhos, sobr, boca, ph: 0 }; return g;
  }
  // expressoes: neutro, tenso, susto, alivio, duvida, foco
  const EXP = { neutro: [0, 0, 1, 1, 0.12, 0.03], tenso: [-0.28, 0.28, 1, 0.9, 0.09, 0.025], susto: [0.25, -0.25, 1.35, 1.35, 0.08, 0.08], alivio: [0.18, -0.18, 1, 1, 0.16, 0.05], duvida: [0.32, 0.0, 1.1, 1.0, 0.09, 0.03], foco: [-0.12, 0.12, 0.85, 0.85, 0.1, 0.025] };
  function exprAt(p, lista, t) {
    const u = p.userData; if (!u.boca) return; let cur = EXP.neutro.slice();
    for (const [tk, nome] of (lista || [])) { if (t < tk) break; const alvo = EXP[nome] || EXP.neutro; const s = smooth(lin(t, tk, tk + 0.35)); cur = cur.map((v, i) => lerp(v, alvo[i], s)); }
    u.sobr[0].rotation.z = cur[0]; u.sobr[1].rotation.z = cur[1]; u.sobr[0].position.y = 0.11 + Math.abs(cur[0]) * 0.03 * (cur[0] > 0 ? 1 : -0.5); u.sobr[1].position.y = u.sobr[0].position.y;
    const pisca = ((t * 0.37 + u.ph) % 1) > 0.965 ? 0.12 : 1;
    u.olhos.forEach(o => o.scale.set(cur[2], cur[3] * pisca, 1));
    u.boca.scale.set(cur[4] / 0.12, cur[5] / 0.03, 1);
  }
  function anima(p, t, modo = "parado") { const u = p.userData; const ph = u.ph; p.userData.salto = 0;
    u.pernas.forEach(pe => pe.rotation.x = 0); u.bracos.forEach(b => { b.rotation.set(0, 0, 0); }); u.cab.rotation.set(0, 0, 0); if (p.userData.y0 !== undefined) p.position.y = p.userData.y0;
    if (modo === "andando") { u.pernas.forEach((pe, i) => pe.rotation.x = Math.sin(t * 7 + (i ? Math.PI : 0)) * 0.5); u.bracos.forEach((b, i) => b.rotation.x = Math.sin(t * 7 + (i ? 0 : Math.PI)) * 0.4); p.position.y = (p.userData.y0 || 0) + Math.abs(Math.sin(t * 7)) * 0.03; }
    else if (modo === "digitando") { u.bracos.forEach((b, i) => { b.rotation.x = -1.15 + Math.sin(t * 14 + i * 2) * 0.06; b.rotation.z = (i ? -1 : 1) * 0.12; }); u.cab.rotation.x = 0.12; }
    else if (modo === "apontando") { u.bracos[1].rotation.x = -1.4; u.bracos[1].rotation.z = -0.35; u.cab.rotation.y = -0.2; }
    else if (modo === "comemora") { u.bracos.forEach((b, i) => { b.rotation.z = (i ? 1 : -1) * (2.5 + Math.sin(t * 8) * 0.15); }); p.userData.salto = Math.abs(Math.sin(t * 6)) * 0.06; }
    else if (modo === "maos_cabeca") { u.bracos.forEach((b, i) => { b.rotation.x = -2.6; b.rotation.z = (i ? -1 : 1) * 0.55; }); }
    else if (modo === "fala") { u.bracos[1].rotation.x = -1.5 + Math.sin(t * 3) * 0.12; u.bracos[1].rotation.z = -0.25; u.cab.rotation.y = Math.sin(t * 1.4) * 0.12; }
    else { u.bracos.forEach((b, i) => b.rotation.x = Math.sin(t * 1.5 + ph + i) * 0.05); u.cab.rotation.y = Math.sin(t * 0.6 + ph) * 0.12; }
  }
  const rnd = mulberry32(31);
  function figurante(i) { return gente({ camisa: [0xDCE3EA, 0xF4D6C4, 0xCFE1D6, 0xE9E2F2, 0xF1E6C8, 0xD5E4F1, 0xE2D4C8][i % 7], calca: [P.gra2, 0x34405A, 0x4A3B30][i % 3], pele: P.pele[i % 4], cabelo: P.cabelo[(i + 1) % 4], longo: i % 3 === 1, gravata: i % 4 === 2 ? 0x34405A : null }); }

  // ---------- objetos de cena
  function mesa(w = 2.2, d = 1.0, cor = P.madeira) { const g = grp(); g.add(box(w, 0.08, d, cor, 0, 0.76, 0)); for (const [x, z] of [[-w / 2 + 0.08, -d / 2 + 0.08], [w / 2 - 0.08, -d / 2 + 0.08], [-w / 2 + 0.08, d / 2 - 0.08], [w / 2 - 0.08, d / 2 - 0.08]]) g.add(box(0.06, 0.76, 0.06, P.madeiraEsc, x, 0.38, z)); g.add(box(w - 0.2, 0.6, 0.04, cor, 0, 0.42, -d / 2 + 0.06)); return g; }
  function monitor(t) { const g = grp(); g.add(box(0.08, 0.32, 0.08, P.gra2, 0, 0.98, 0)); g.add(box(0.36, 0.03, 0.22, P.gra2, 0, 0.815, 0)); g.add(box(0.98, 0.6, 0.05, P.gra, 0, 1.38, 0)); const s = placa(0.92, 0.54, t); s.position.set(0, 1.38, 0.04); g.add(s); g.userData.tela = s; return g; }
  function cadeira(cor = P.gra2) { const g = grp(); g.add(box(0.5, 0.08, 0.5, cor, 0, 0.48, 0)); g.add(box(0.5, 0.55, 0.07, cor, 0, 0.8, -0.24)); g.add(cyl(0.04, 0.04, 0.45, 0x444444, 0, 0.24, 0, 6)); return g; }
  function planta(s = 1) { const g = grp(); g.add(cyl(0.16 * s, 0.12 * s, 0.3 * s, 0xC9734A, 0, 0.15 * s, 0, 10)); for (let i = 0; i < 5; i++) { const f = mesh(new THREE.IcosahedronGeometry(0.17 * s, 0), [0x5FAE66, 0x7DC47A, 0x4C9A57][i % 3], Math.cos(i * 1.3) * 0.12 * s, 0.42 * s + i * 0.06 * s, Math.sin(i * 1.3) * 0.12 * s); g.add(f); } return g; }
  function caixaPC(t) { const g = grp(); g.add(box(0.9, 0.6, 0.7, 0xC9A27A, 0, 0.3, 0)); const lado = placa(0.62, 0.42, t); lado.position.set(0, 0.32, 0.352); g.add(lado); g.add(box(0.92, 0.04, 0.12, 0xD8B48A, 0, 0.6, 0)); return g; }
  function lampada(y) { const g = grp(0, y, 0); g.add(cyl(0.02, 0.02, 0.5, 0x333333, 0, 0.25, 0, 5)); g.add(cyl(0.12, 0.28, 0.18, 0x2F3A33, 0, -0.08, 0, 10)); g.add(sph(0.08, 0xFFF4D6, 0, -0.16, 0, 8, { emissive: 0xFFE7A8, emissiveIntensity: 1.5 })); return g; }

  // ---------- os cenarios
  const SETS = { cidade: [0, 0, 0], predio: [150, 0, 0], escritorio: [300, 0, 0], arena: [450, 0, 0], podio: [600, 0, 0], raiox: [750, 0, 0], habil: [900, 0, 0], torre: [1050, 0, 0], linha: [1200, 0, 0], rito: [1350, 0, 0], balanca: [1550, 0, 0], trilha: [1750, 0, 0], dispensa: [1950, 0, 0], ata: [2150, 0, 0], plano: [2450, 0, 0] };
  const BGSET = { cidade: "ceu", predio: "ceu", escritorio: "sala", arena: "arena", podio: "arena", raiox: "arena", habil: "sala", torre: "arena", linha: "arena", rito: "arena", balanca: "arena", trilha: "arena", dispensa: "arena", ata: "arena", plano: "arena" };
  const R = {}; for (const n in SETS) { R[n] = grp(...SETS[n]); scene.add(R[n]); }
  const TX = {};

  // ===== A: cidade (prefeitura) =====
  { const A = R.cidade; A.add(K.chao(120, 90, P.grama)); A.add(K.grama(1400, 110, 30, 0, 26, 3));
    A.add(box(120, 0.05, 8, P.asfalto, 0, 0.02, 14)); for (let x = -56; x < 56; x += 4) A.add(box(2, 0.06, 0.18, P.sup, x, 0.04, 14));
    A.add(box(40, 0.12, 6, P.pedra, 0, 0.06, 8)); // praca
    const pref = grp(0, 0, -2); A.add(pref);
    for (let i = 0; i < 4; i++) pref.add(box(16 - i * 0.6, 0.22, 3.6 - i * 0.5, P.pedra, 0, 0.11 + i * 0.22, 4.4 - i * 0.25)); // escadaria
    pref.add(box(15, 6.2, 6, P.creme, 0, 3.1 + 0.9, 0)); pref.add(box(15.6, 0.5, 6.6, P.sup, 0, 7.25, 0));
    for (let i = 0; i < 6; i++) { const c = cyl(0.36, 0.42, 5.4, P.sup, -5.5 + i * 2.2, 3.6, 3.4, 14); pref.add(c); }
    pref.add(box(13.6, 0.5, 1.2, P.sup, 0, 6.55, 3.4));
    const fr = new THREE.Mesh(new THREE.CylinderGeometry(4.2, 4.2, 1.2, 3, 1), mat(P.sup)); fr.rotation.set(Math.PI / 2, 0, Math.PI / 2); fr.scale.set(1, 1, 0.45); fr.position.set(0, 8.4, 3.0); pref.add(fr);
    for (let r = 0; r < 2; r++) for (let i = 0; i < 6; i++) pref.add(box(0.9, 1.3, 0.06, 0x6E8FA0, -5.5 + i * 2.2, 2.4 + r * 2.4, 3.03, { emissive: 0x2A4A5A, emissiveIntensity: 0.25 }));
    pref.add(box(2.0, 2.4, 0.06, 0x5A3E2A, 0, 2.1, 3.04));
    TX.pref = tex(1024, 160, (g, w, h) => { txt(g, "PREFEITURA MUNICIPAL", w / 2, h / 2, 74, "#243D32", 700); });
    const nome = placa(9, 1.4, TX.pref); nome.position.set(0, 6.55, 4.02); pref.add(nome);
    const mastro = cyl(0.06, 0.06, 9, 0xBFC5CC, 9.5, 4.5, 4.5, 8); pref.add(mastro);
    const band = new THREE.Mesh(new THREE.PlaneGeometry(2.4, 1.5, 12, 4), new THREE.MeshStandardMaterial({ color: P.flo, side: THREE.DoubleSide, flatShading: true, roughness: 0.8 })); band.position.set(10.75, 8.1, 4.5); band.castShadow = true; pref.add(band); A.userData.band = band;
    band.userData.base = band.geometry.attributes.position.array.slice();
    const listra = new THREE.Mesh(new THREE.PlaneGeometry(2.4, 0.3, 12, 1), new THREE.MeshStandardMaterial({ color: P.lim, side: THREE.DoubleSide, flatShading: true })); listra.position.set(0, 0, 0.01); band.add(listra);
    // caixas de computador na calcada: o que a prefeitura vai comprar
    TX.cx = tex(512, 340, (g, w, h) => { g.fillStyle = "#C9A27A"; g.fillRect(0, 0, w, h); g.strokeStyle = "#5A3E2A"; g.lineWidth = 14; rr(g, 150, 60, 212, 150, 14); g.stroke(); g.fillStyle = "#5A3E2A"; g.fillRect(236, 210, 40, 40); g.fillRect(190, 250, 132, 16); txt(g, "COMPUTADOR", w / 2, 305, 44, "#5A3E2A", 700); });
    const pilha = grp(-6.5, 0, 7.6); A.add(pilha); A.userData.caixas = [];
    for (let i = 0; i < 12; i++) { const c = caixaPC(TX.cx); const col = i % 4, lin_ = Math.floor(i / 4); c.position.set(col * 0.95 - 1.4, lin_ * 0.62, (i % 2) * 0.05); c.rotation.y = (i % 3 - 1) * 0.06; pilha.add(c); A.userData.caixas.push(c); }
    for (const [x, z, h] of [[-14, 6, 4.4], [14, 6, 4.0], [-20, -4, 5], [20, -6, 4.6], [-26, 10, 3.8], [26, 9, 4.2], [-11, -10, 4], [12, -11, 4.5]]) { const a = K.arvore(h, Math.round(x * 3 + z)); a.position.set(x, 0, z); A.add(a); }
    for (const x of [-18, -9, 9, 18]) { const p = K.poste(4.5); p.position.set(x, 0, 10.6); A.add(p); }
    A.userData.pedestres = []; for (let i = 0; i < 5; i++) { const pp = figurante(i + 2); pp.userData.ph = i; A.add(pp); A.userData.pedestres.push(pp); }
  }

  // ===== B: predio em corte (sete empresas) =====
  const salas = [];
  { const B = R.predio; B.add(K.chao(80, 60, P.grama)); B.add(K.grama(800, 70, 20, 0, 14, 5)); B.add(box(80, 0.05, 6, P.asfalto, 0, 0.02, 9));
    const W_ = 3.4, H_ = 3.0, D_ = 3.2; const pos = [[-1.5, 0], [-0.5, 0], [0.5, 0], [1.5, 0], [-1, 1], [0, 1], [1, 1]];
    const fr = grp(0, 0, 0); B.add(fr);
    fr.add(box(4 * W_ + 0.6, 0.3, D_ + 0.4, P.sup, 0, 0, 0)); fr.add(box(4 * W_ + 0.6, 0.3, D_ + 0.4, P.sup, 0, H_ + 0.15, 0)); fr.add(box(3 * W_ + 0.6, 0.3, D_ + 0.4, P.sup, 0, 2 * H_ + 0.3, 0));
    for (const x of [-2, -1, 0, 1, 2]) fr.add(box(0.22, H_, D_ + 0.4, P.sup, x * W_, 0.15 + H_ / 2, 0)); for (const x of [-1.5, -0.5, 0.5, 1.5]) fr.add(box(0.22, H_, D_ + 0.4, P.sup, x * W_, H_ + 0.3 + H_ / 2, 0));
    fr.add(box(4 * W_ + 0.6, 2 * H_ + 0.6, 0.2, P.parede2, 0, H_ + 0.3, -D_ / 2 - 0.1)); // fundo
    // borda de corte em verde-limao (o raio-x)
    for (const [x, y, w, h] of [[0, 0.3, 4 * W_ + 0.7, 0.06], [0, H_ + 0.45, 4 * W_ + 0.7, 0.06], [0, 2 * H_ + 0.6, 3 * W_ + 0.7, 0.06]]) fr.add(box(w, h, 0.06, P.lim, x, y, D_ / 2 + 0.22, { emissive: P.lim, emissiveIntensity: 0.6 }));
    pos.forEach(([cx, fl], i) => { const s = grp(cx * W_, fl * (H_ + 0.15) + 0.15, 0); fr.add(s);
      s.add(box(W_ - 0.24, 0.05, D_, i === 6 ? 0xCFE3D2 : 0xE8DCCB, 0, 0.0, 0)); s.add(box(W_ - 0.24, H_ - 0.2, 0.06, [0xF2E6D8, 0xE3EEF2, 0xF0E9DA, 0xE7F0E3, 0xF3E3E3, 0xE6E9F5, 0xE4F2DA][i], 0, (H_ - 0.2) / 2 + 0.03, -D_ / 2 + 0.06));
      const m = mesa(1.6, 0.7); m.position.set(0, 0, 0.1); s.add(m);
      const tt = tex(512, 300, (g, w, h) => { g.fillStyle = "#0E1A14"; g.fillRect(0, 0, w, h); }); const mo = monitor(tt); mo.position.set(0, 0, -0.05); mo.scale.set(0.9, 0.9, 0.9); s.add(mo);
      const p = i === 6 ? gente({ camisa: P.flo, calca: P.gra2, pele: P.pele[1], cabelo: P.cabelo[0], oculos: true }) : figurante(i); p.position.set(0, 0, -0.75); p.rotation.y = 0; p.userData.ph = i * 0.9; s.add(p);
      const l = lampada(H_ - 0.35); s.add(l);
      const qt = tex(256, 256, (g, w, h) => { g.fillStyle = "rgba(16,18,24,0.85)"; g.beginPath(); g.arc(w / 2, h / 2, 110, 0, Math.PI * 2); g.fill(); txt(g, "?", w / 2, h / 2 + 6, 170, "#A8F27A", 700); });
      const q = placa(0.7, 0.7, qt); q.position.set(0, 2.55, 0.6); q.visible = false; s.add(q);
      salas.push({ s, tt, mo, p, q, i }); });
    for (const [x, z, h] of [[-12, 4, 4], [12, 3, 4.4], [-16, -5, 5], [16, -4, 4.8]]) { const a = K.arvore(h, Math.round(x * 5 + z)); a.position.set(x, 0, z); B.add(a); }
  }
  function telaNumero(sala, n, cor = "#A8F27A") { retex(sala.tt, (g, w, h) => { g.fillStyle = "#0E1A14"; g.fillRect(0, 0, w, h); txt(g, "EMPRESA", w / 2, 80, 46, "#B8C5BC", 600); txt(g, String(n).padStart(2, "0"), w / 2, 190, 140, cor, 700); }); }

  // ===== C: escritorio do protagonista =====
  const prot = gente({ camisa: P.flo, calca: P.gra2, pele: P.pele[1], cabelo: P.cabelo[0], oculos: true }); prot.userData.ph = 0.4;
  const docs = []; let envelope, calTex, telaEsc;
  { const C = R.escritorio; C.add(box(14, 0.2, 12, 0xC9A57E, 0, -0.1, 0)); for (let x = -7; x < 7; x += 0.7) C.add(box(0.02, 0.2, 12, 0xB58F67, x, -0.09, 0));
    C.add(box(14, 6, 0.3, P.parede, 0, 3, -4)); C.add(box(0.3, 6, 12, 0xE6DCCD, -7, 3, 2));
    // janela com a cidade
    C.add(box(3.6, 2.4, 0.32, P.sup, 3.6, 3.0, -4)); const vt = tex(512, 340, (g, w, h) => { const gr = g.createLinearGradient(0, 0, 0, h); gr.addColorStop(0, "#9FD6F0"); gr.addColorStop(1, "#E9F6FB"); g.fillStyle = gr; g.fillRect(0, 0, w, h); g.fillStyle = "#C9D6DC"; for (let i = 0; i < 8; i++) { const bw = 40 + (i * 37) % 50, bh = 80 + (i * 53) % 140; g.fillRect(i * 66, h - bh, bw, bh); } g.fillStyle = "#7DC47A"; g.fillRect(0, h - 26, w, 26); });
    const jan = placa(3.3, 2.1, vt); jan.position.set(3.6, 3.0, -3.83); C.add(jan); C.add(box(0.08, 2.1, 0.05, P.sup, 3.6, 3.0, -3.8)); C.add(box(3.3, 0.08, 0.05, P.sup, 3.6, 3.0, -3.8));
    // calendario
    calTex = tex(512, 560, (g, w, h) => {});
    const cal = placa(1.2, 1.32, calTex); cal.position.set(-2.3, 2.55, -3.83); C.add(cal);
    // estante e planta
    C.add(box(2.2, 2.6, 0.5, P.madeiraEsc, -4.8, 1.3, -3.6)); for (let i = 0; i < 4; i++) C.add(box(2.1, 0.06, 0.48, P.madeira, -4.8, 0.4 + i * 0.65, -3.55)); for (let i = 0; i < 9; i++) C.add(box(0.18, 0.5, 0.36, [P.flo, 0xC9734A, 0x34405A, P.lim, 0xE4DED2][i % 5], -5.7 + i * 0.22, 1.32 + Math.floor(i / 5) * 0.65, -3.5));
    const pl = planta(1.6); pl.position.set(-3, 0, -3.2); C.add(pl);
    const m = mesa(2.6, 1.2); m.position.set(0, 0, -1.2); C.add(m);
    telaEsc = tex(1024, 600, (g, w, h) => {}); const mo = monitor(telaEsc); mo.position.set(0.2, 0, -1.55); mo.scale.set(1.25, 1.25, 1.25); C.add(mo);
    C.add(box(0.7, 0.03, 0.24, 0x2A2F35, 0.2, 0.81, -0.95)); C.add(box(0.12, 0.03, 0.18, 0x2A2F35, 0.85, 0.81, -0.95));
    const xc = cyl(0.07, 0.06, 0.14, P.sup, -0.9, 0.87, -1.0, 10); C.add(xc);
    const ch = cadeira(); ch.position.set(0.2, 0, 0.35); ch.rotation.y = Math.PI; C.add(ch);
    prot.position.set(0.2, 0, -0.35); prot.rotation.y = Math.PI; C.add(prot);
    // o edital: pilha que se abre em secoes (raio-x)
    const nomes = ["OBJETO", "ESPECIFICAÇÃO", "HABILITAÇÃO", "PRAZOS"];
    nomes.forEach((n, i) => { const t = tex(640, 400, (g, w, h) => { g.fillStyle = "#FFFFFF"; g.fillRect(0, 0, w, h); g.fillStyle = "#243D32"; g.fillRect(0, 0, w, 86); txt(g, n, w / 2, 46, 52, "#FFFFFF", 700); g.fillStyle = "#C9D1CC"; for (let k = 0; k < 7; k++) g.fillRect(48, 120 + k * 36, (k % 3 === 2 ? 360 : 540), 14); g.fillStyle = "#A8F27A"; g.fillRect(48, 120 + (i + 1) * 36, 300, 14); });
      const d = grp(); const fl = box(1.6, 0.03, 1.0, 0xFFFFFF, 0, 0, 0); d.add(fl); const top_ = placa(1.6, 1.0, t); top_.rotation.x = -Math.PI / 2; top_.position.y = 0.03; d.add(top_); d.position.set(-0.9, 0.82 + i * 0.035, -1.05); C.add(d); docs.push(d); });
    // envelope da proposta
    envelope = grp(); { const ev = box(0.9, 0.04, 0.6, P.sup, 0, 0, 0); envelope.add(ev); const ab = box(0.9, 0.02, 0.34, 0xE4DED2, 0, 0.03, -0.13); ab.rotation.x = 0.3; envelope.add(ab); const sl = cyl(0.08, 0.08, 0.02, P.lim, 0, 0.05, 0.05, 12, { emissive: P.lim, emissiveIntensity: 0.6 }); envelope.add(sl); }
    envelope.visible = false; C.add(envelope);
    const luz = new THREE.PointLight(0xFFE7B8, 6, 12, 1.5); luz.position.set(0, 4.6, 0.5); C.add(luz);
  }
  function desenhaCal(dias) { const n = Math.round(dias); if (calTex.userData.n === n) return; calTex.userData.n = n; retex(calTex, (g, w, h) => { g.fillStyle = "#FFFFFF"; g.fillRect(0, 0, w, h); g.fillStyle = "#243D32"; g.fillRect(0, 0, w, 110); if (n < 1) { txt(g, "DEZEMBRO", w / 2, 58, 46, "#FFFFFF", 700); g.fillStyle = "#D8E0D9"; for (let r = 0; r < 5; r++) for (let c = 0; c < 6; c++) g.fillRect(40 + c * 76, 150 + r * 76, 56, 56); return; } txt(g, "EDITAL NO AR", w / 2, 58, 46, "#FFFFFF", 700); txt(g, String(n), w / 2, 300, 230, "#243D32", 700); txt(g, "dias úteis", w / 2, 470, 54, "#59616E", 600); }); }
  function desenhaTelaEsc(modo) { retex(telaEsc, (g, w, h) => { g.fillStyle = "#F4F6F9"; g.fillRect(0, 0, w, h); g.fillStyle = "#243D32"; g.fillRect(0, 0, w, 80); txt(g, modo === "proposta" ? "Proposta enviada" : "Edital: aquisição de computadores", 40, 42, 36, "#FFFFFF", 600, "left");
    if (modo === "proposta") { g.fillStyle = "#E1F4D4"; rr(g, 60, 140, w - 120, 300, 26); g.fill(); txt(g, "R$ 438.000,00", w / 2, 260, 96, "#243D32", 700); txt(g, "Registrada no sistema", w / 2, 360, 40, "#59616E", 500); }
    else { for (let k = 0; k < 8; k++) { g.fillStyle = k === 2 ? "#A8F27A" : "#D8E0D9"; g.fillRect(60, 130 + k * 52, k === 2 ? 520 : (k % 2 ? 760 : 880), 22); } } }); }

  // ===== D: arena (a sala do pregao) =====
  const pulpitos = []; let placarTex, pregoeiro, feixes = [];
  { const D = R.arena; const piso = new THREE.Mesh(new THREE.CylinderGeometry(16, 16, 0.3, 64), mat(0x16201B)); piso.position.y = -0.15; piso.receiveShadow = true; D.add(piso);
    for (const r of [4, 7.5, 11, 14.5]) { const an = new THREE.Mesh(new THREE.RingGeometry(r - 0.04, r + 0.04, 96), basic(P.lim, { transparent: true, opacity: 0.35, side: THREE.DoubleSide })); an.rotation.x = -Math.PI / 2; an.position.y = 0.02; D.add(an); }
    for (let i = 0; i < 24; i++) { const a = i / 24 * Math.PI * 2; const l = box(0.04, 0.01, 12, P.lim, 0, 0.02, 0, { emissive: P.lim, emissiveIntensity: 0.4, transparent: true, opacity: 0.18 }); l.rotation.y = a; l.position.set(Math.sin(a) * 9, 0.02, Math.cos(a) * 9); D.add(l); }
    // placar holografico ao fundo
    placarTex = tex(1024, 1024, (g, w, h) => {});
    const pl = placa(7.2, 7.2, placarTex); pl.position.set(0, 4.7, -9.5); D.add(pl);
    const mold = new THREE.Mesh(new THREE.BoxGeometry(7.6, 7.6, 0.2), mat(P.gra, { emissive: 0x0B1410 })); mold.position.set(0, 4.7, -9.65); D.add(mold);
    for (const x of [-3.9, 3.9]) D.add(box(0.14, 7.6, 0.14, P.lim, x, 2.6, -9.45, { emissive: P.lim, emissiveIntensity: 0.9 }));
    // pregoeiro na mesa central, de frente para os pulpitos
    const mp = grp(0, 0, -6.2); D.add(mp); mp.add(box(3.2, 1.05, 1.0, P.flo, 0, 0.52, 0)); mp.add(box(3.3, 0.06, 1.1, P.lim, 0, 1.06, 0, { emissive: P.lim, emissiveIntensity: 0.5 }));
    const tp = tex(512, 128, (g, w, h) => { txt(g, "PREGOEIRO", w / 2, h / 2, 64, "#A8F27A", 700); }); const pt = placa(2.4, 0.6, tp); pt.position.set(0, 0.55, 0.51); mp.add(pt);
    pregoeiro = gente({ camisa: 0x2D3640, calca: P.gra2, pele: P.pele[2], cabelo: P.cabelo[2], gravata: P.lim, oculos: false }); pregoeiro.position.set(0, 0, -1.2); pregoeiro.userData.ph = 2; mp.add(pregoeiro);
    // sete pulpitos em arco
    for (let i = 0; i < 7; i++) { const a = (-60 + i * 20) * Math.PI / 180; const g = grp(Math.sin(a) * 9.5, 0, Math.cos(a) * 9.5 - 3.2); g.rotation.y = a + Math.PI; D.add(g);
      g.add(box(1.5, 1.15, 0.8, P.gra2, 0, 0.58, 0)); const borda = box(1.56, 0.06, 0.86, P.flo2, 0, 1.17, 0); g.add(borda);
      const nt = tex(256, 160, (gg, w, h) => { gg.fillStyle = "#0E1A14"; gg.fillRect(0, 0, w, h); txt(gg, String(i + 1).padStart(2, "0"), w / 2, h / 2 + 4, 110, i === 2 ? "#A8F27A" : "#F4F6F9", 700); });
      const np = placa(1.0, 0.62, nt); np.position.set(0, 0.62, 0.41); g.add(np); np.rotation.y = Math.PI * 0; // frente do pulpito para o centro
      const pess = i === 2 ? gente({ camisa: P.flo, calca: P.gra2, pele: P.pele[1], cabelo: P.cabelo[0], oculos: true }) : gente({ camisa: 0x8A939E, calca: 0x59616E, cor_rosto: 0x9AA3AD, cabelo: 0x59616E, sem_rosto: true });
      pess.position.set(0, 0, -0.75); g.add(pess);
      const mk = tex(256, 256, (gg, w, h) => { gg.fillStyle = "#0E1A14"; gg.beginPath(); gg.arc(w / 2, h / 2, 118, 0, 6.3); gg.fill(); gg.strokeStyle = i === 2 ? "#A8F27A" : "#59616E"; gg.lineWidth = 12; gg.stroke(); txt(gg, String(i + 1).padStart(2, "0"), w / 2, h / 2 + 4, 120, i === 2 ? "#A8F27A" : "#F4F6F9", 700); });
      const masc = placa(0.62, 0.62, mk); masc.position.set(i === 2 ? -0.8 : 0, i === 2 ? 2.15 : 1.85, -0.5); masc.userData.y0 = masc.position.y; g.add(masc);
      const anel = new THREE.Mesh(new THREE.RingGeometry(1.05, 1.18, 48), basic(i === 2 ? P.lim : 0x59616E, { transparent: true, opacity: i === 2 ? 0.9 : 0.4, side: THREE.DoubleSide })); anel.rotation.x = -Math.PI / 2; anel.position.y = 0.03; g.add(anel);
      const luz = box(1.5, 0.05, 0.05, P.lim, 0, 1.2, 0.43, { emissive: P.lim, emissiveIntensity: 0 }); g.add(luz);
      const check = tex(128, 128, (gg, w, h) => { gg.fillStyle = "#A8F27A"; gg.beginPath(); gg.arc(64, 64, 58, 0, 6.3); gg.fill(); gg.strokeStyle = "#101218"; gg.lineWidth = 14; gg.beginPath(); gg.moveTo(34, 66); gg.lineTo(56, 88); gg.lineTo(96, 42); gg.stroke(); });
      const ck = placa(0.5, 0.5, check); ck.position.set(0.55, 1.6, 0.42); ck.visible = false; g.add(ck);
      pulpitos.push({ g, pess, masc, luz, ck, i, a }); }
    // feixes de lance: do pulpito ao placar
    for (let k = 0; k < 6; k++) { const f = new THREE.Mesh(new THREE.CylinderGeometry(0.06, 0.06, 1, 6), basic(P.lim, { transparent: true, opacity: 0.9 })); f.visible = false; D.add(f); feixes.push(f); }
    const amb = new THREE.PointLight(0xA8F27A, 18, 30, 1.6); amb.position.set(0, 7, -6); D.add(amb);
  }
  const brl = (v) => "R$ " + Math.round(v).toLocaleString("pt-BR");
  function desenhaPlacar(t) {
    const L = G.lances || []; let melhor = null, ultimo = null; for (const [tk, idx, v] of L) { if (t >= tk) { melhor = v; ultimo = [tk, idx]; } }
    const modo = Math.round(kf(G.placar_modo, t, 0, 0.01));
    // relogio: interpolacao linear entre chaves [t, segundos]
    const RK = G.relogio || []; let seg = RK.length ? RK[0][1] : 0; for (let i = 0; i < RK.length; i++) { const [tk, s] = RK[i]; if (t < tk) break; const nx = RK[i + 1]; seg = nx && t < nx[0] ? lerp(s, nx[1], (t - tk) / (nx[0] - tk)) : s; }
    seg = Math.max(0, seg);
    const flash = ultimo ? clamp01(1 - (t - ultimo[0]) / 0.6) : 0;
    retex(placarTex, (g, w, h) => {
      g.fillStyle = "rgba(14,26,20,0.92)"; g.fillRect(0, 0, w, h);
      g.strokeStyle = "rgba(168,242,122,0.35)"; g.lineWidth = 4; for (let y = 0; y < h; y += 64) { g.beginPath(); g.moveTo(0, y); g.lineTo(w, y); g.stroke(); }
      if (modo === 0) { txt(g, "SESSÃO PÚBLICA", w / 2, 300, 70, "#B8C5BC", 600); txt(g, G.placar_hora || "10:00", w / 2, 520, 260, "#F4F6F9", 700); txt(g, G.placar_tipo || "Pregão eletrônico", w / 2, 740, 64, "#A8F27A", 600); return; }
      if (modo >= 5) { const M = { 5: ["HABILITAÇÃO", "EMPRESA 02", "INABILITADA", "#FF6B5B"], 9: ["RECURSO", "EMPRESA 02", "INTENÇÃO", "#F2C94C"], 10: ["DECISÃO", "RECURSO", "NEGADO", "#A8F27A"], 6: ["HABILITAÇÃO", "EMPRESA 03", "EM ANÁLISE", "#F2C94C"], 7: ["DILIGÊNCIA", "CERTIDÃO FGTS", "ATUALIZADA", "#A8F27A"], 8: ["HABILITADA", "EMPRESA 03", "R$ 438.000", "#A8F27A"] }[modo];
        txt(g, M[0], w / 2, 250, 72, "#B8C5BC", 600); txt(g, M[1], w / 2, 410, 96, "#F4F6F9", 700); txt(g, M[2], w / 2, 610, M[2].length > 12 ? 78 : 120, M[3], 700); return; }
      if (modo === 4) { txt(g, "EM NEGOCIAÇÃO", w / 2, 250, 72, "#F2C94C", 600); txt(g, "EMPRESA 02", w / 2, 400, 90, "#A8F27A", 700); txt(g, "R$ 438.000", w / 2, 620, 150, "#F4F6F9", 700); txt(g, "01 desclassificada", w / 2, 800, 54, "#FF6B5B", 600); return; }
      if (modo === 3) { txt(g, "PROPOSTA ACEITA", w / 2, 250, 72, "#B8C5BC", 600); txt(g, "EMPRESA 02", w / 2, 400, 90, "#A8F27A", 700); txt(g, "R$ 438.000", w / 2, 620, 150, "#F4F6F9", 700); return; }
      txt(g, modo === 2 ? "DISPUTA ENCERRADA" : "MELHOR LANCE", w / 2, 150, 66, modo === 2 ? "#FF6B5B" : "#B8C5BC", 600);
      g.save(); g.globalAlpha = 1; txt(g, melhor ? brl(melhor) : (G.placar_ini || "R$ 480.000"), w / 2, 330, 150, flash > 0.3 ? "#A8F27A" : "#F4F6F9", 700); g.restore();
      txt(g, "de quem? ninguém sabe", w / 2, 450, 46, "#59616E", 500);
      // relogio circular
      const cx = w / 2, cy = 740, r = 190; g.lineWidth = 26; g.strokeStyle = "rgba(168,242,122,0.18)"; g.beginPath(); g.arc(cx, cy, r, 0, 6.2832); g.stroke();
      const frac = clamp01(seg / (G.relogio_max || 120)); g.strokeStyle = seg < 30 ? "#FF6B5B" : "#A8F27A"; g.beginPath(); g.arc(cx, cy, r, -Math.PI / 2, -Math.PI / 2 + frac * 6.2832); g.stroke();
      const mm = Math.floor(seg / 60), ss = Math.floor(seg % 60); if (G.relogio_h) { txt(g, `${Math.floor(seg/60)}h${String(Math.floor(seg%60)).padStart(2,'0')}`, cx, cy, 110, "#F4F6F9", 700); return; } txt(g, `${String(mm).padStart(2, "0")}:${String(ss).padStart(2, "0")}`, cx, cy, 120, seg < 30 ? "#FF6B5B" : "#F4F6F9", 700);
    });
  }

  // ===== E: podio =====
  const podio = {}; { const E = R.podio; const piso = new THREE.Mesh(new THREE.CylinderGeometry(14, 14, 0.3, 48), mat(0x16201B)); piso.position.y = -0.15; E.add(piso);
    for (const r of [5, 9]) { const an = new THREE.Mesh(new THREE.RingGeometry(r - 0.04, r + 0.04, 96), basic(P.lim, { transparent: true, opacity: 0.3, side: THREE.DoubleSide })); an.rotation.x = -Math.PI / 2; an.position.y = 0.02; E.add(an); }
    const PV = G.podio_v || ["R$ 399 mil", "R$ 426 mil", "R$ 438 mil"]; const defs = [{ k: 1, x: 0, h: 2.6, v: PV[0], c: P.flo }, { k: 2, x: -2.7, h: 1.8, v: PV[1], c: P.flo2 }, { k: 3, x: 2.7, h: 1.5, v: PV[2], c: 0x3B4A42 }];
    for (const d of defs) { const g = grp(d.x, 0.012, 0); E.add(g); g.add(box(2.4, d.h, 2.0, d.c, 0, d.h / 2, 0)); g.add(box(2.46, 0.07, 2.06, P.lim, 0, d.h, 0, { emissive: P.lim, emissiveIntensity: 0.5 }));
      const pinta = (k, v) => (gg, w, h) => { txt(gg, k + "º", w / 2, 120, 150, "#A8F27A", 700); txt(gg, v, w / 2, 300, 84, "#F4F6F9", 700); };
      const t = tex(512, 400, pinta(d.k, d.v)); t.userData.pinta = pinta; const pw = Math.min(2.2, (d.h - 0.12) * 1.28); const f = placa(pw, pw / 1.28, t); f.position.set(0, d.h / 2 - 0.02, 1.01); g.add(f); podio[d.k] = { g, h: d.h, x: d.x, t, v: d.v }; }
    // figuras: 01 e 02 sem rosto, voce com rosto
    podio.f1 = gente({ camisa: 0x8A939E, calca: 0x59616E, cor_rosto: 0x9AA3AD, cabelo: 0x59616E, sem_rosto: true }); podio.f2 = gente({ camisa: 0x8A939E, calca: 0x59616E, cor_rosto: 0x9AA3AD, cabelo: 0x59616E, sem_rosto: true });
    podio.fv = gente({ camisa: P.flo, calca: P.gra2, pele: P.pele[1], cabelo: P.cabelo[0], oculos: true }); podio.fv.userData.ph = 1;
    for (const f of [podio.f1, podio.f2, podio.fv]) E.add(f);
    const nm = (n) => tex(256, 256, (gg, w, h) => { gg.fillStyle = "#0E1A14"; gg.beginPath(); gg.arc(w / 2, h / 2, 118, 0, 6.3); gg.fill(); gg.strokeStyle = "#59616E"; gg.lineWidth = 12; gg.stroke(); txt(gg, n, w / 2, h / 2 + 4, 120, "#F4F6F9", 700); });
    podio.m1 = placa(0.62, 0.62, nm("01")); podio.m2 = placa(0.62, 0.62, nm("02")); E.add(podio.m1); E.add(podio.m2);
    // faixa de 5% (empate ficto): lamina translucida sobre o 1o e o 2o lugares
    podio.faixa = new THREE.Mesh(new THREE.BoxGeometry(5.6, 0.5, 2.3), new THREE.MeshBasicMaterial({ color: P.lim, transparent: true, opacity: 0.0 })); podio.faixa.position.set(0, 2.65, 0); E.add(podio.faixa);
    // X vermelho
    podio.x = grp(0, 4.6, 1.2); for (const r of [0.78, -0.78]) { const b = box(2.4, 0.34, 0.2, P.erro, 0, 0, 0, { emissive: P.erro, emissiveIntensity: 0.6 }); b.rotation.z = r; podio.x.add(b); } podio.x.visible = false; E.add(podio.x);
    const luz = new THREE.PointLight(0xA8F27A, 14, 24, 1.6); luz.position.set(0, 7, 4); E.add(luz);
  }

  // ===== F: raio-x do computador =====
  const rx = {}; { const F = R.raiox; const piso = box(30, 0.3, 24, 0x16201B, 0, -0.15, 0); F.add(piso);
    for (let x = -14; x <= 14; x += 1.5) F.add(box(0.03, 0.01, 24, P.lim, x, 0.01, 0, { transparent: true, opacity: 0.2 })); for (let z = -12; z <= 12; z += 1.5) F.add(box(30, 0.01, 0.03, P.lim, 0, 0.01, z, { transparent: true, opacity: 0.2 }));
    const bancada = box(9, 0.2, 3.4, 0x2A3530, 0, 1.0, 0); F.add(bancada); F.add(box(8.6, 1.0, 3.0, 0x1E2723, 0, 0.5, 0));
    function gabinete(x, fantasma) { const g = grp(x, 1.1, -0.2); g.rotation.y = -Math.PI / 2; g.scale.setScalar(0.85); F.add(g); const cor = fantasma ? P.lim : 0x2B3138;
      const eM = fantasma ? { transparent: true, opacity: 0.12, emissive: P.lim, emissiveIntensity: 0.3 } : {};
      g.add(box(1.4, 2.8, 2.6, cor, 0, 1.4, 0, eM));
      const pl = box(1.15, 2.4, 2.3, 0x2E7A52, 0.05, 1.4, 0, fantasma ? { transparent: true, opacity: 0.3 } : { emissive: 0x1F5F3F, emissiveIntensity: 0.4 }); g.add(pl);
      const lado = grp(0.72, 0, 1.3); const lp = box(0.05, 2.8, 2.6, fantasma ? P.lim : 0x3A424B, 0, 1.4, -1.3, fantasma ? { transparent: true, opacity: 0.15 } : {}); lado.add(lp); g.add(lado);
      const slots = []; for (let i = 0; i < 2; i++) { const sl = box(0.06, 1.2, 0.08, 0x111111, 0.62, 1.8, -0.3 + i * 0.32); g.add(sl); slots.push(sl); }
      const bord = []; for (let i = 0; i < 2; i++) bord.push(box(0.16, 1.3, 0.18, P.erro, 0.62, 1.8, -0.3 + i * 0.32, { transparent: true, opacity: 0.0, emissive: P.erro, emissiveIntensity: 0.8 }));
      bord.forEach(b => g.add(b));
      const rams = []; for (let i = 0; i < 2; i++) { const r = box(0.14, 1.15, 0.12, P.lim, 0.68, 1.8, -0.3 + i * 0.32, { emissive: P.lim, emissiveIntensity: 1.2 }); g.add(r); rams.push(r); }
      return { g, lado, rams, bord }; }
    rx.ed = gabinete(-1.55, true); rx.pr = gabinete(1.55, false); rx.pr.rams[1].visible = false;
    const et = (a, b, cor) => tex(640, 260, (g, w, h) => { g.fillStyle = "rgba(16,18,24,0.88)"; rr(g, 10, 10, w - 20, h - 20, 40); g.fill(); g.strokeStyle = cor; g.lineWidth = 8; rr(g, 10, 10, w - 20, h - 20, 40); g.stroke(); txt(g, a, w / 2, 90, 58, "#B8C5BC", 600); txt(g, b, w / 2, 180, 92, cor, 700); });
    rx.eE = placa(1.9, 0.77, et("EDITAL PEDE", "16 GB", "#A8F27A")); rx.eE.position.set(-1.6, 4.25, 0.8); F.add(rx.eE);
    rx.eP = placa(1.9, 0.77, et("PROPOSTA 01", "8 GB", "#FF6B5B")); rx.eP.position.set(1.6, 4.25, 0.8); F.add(rx.eP);
    rx.x = grp(1.55, 2.4, 1.6); for (const r of [0.78, -0.78]) { const b = box(2.2, 0.3, 0.16, P.erro, 0, 0, 0, { emissive: P.erro, emissiveIntensity: 0.7 }); b.rotation.z = r; rx.x.add(b); } rx.x.visible = false; F.add(rx.x);
    rx.dt = placa(2.7, 0.75, tex(720, 200, (g, w, h) => { g.fillStyle = "#FF6B5B"; rr(g, 10, 10, w - 20, h - 20, 90); g.fill(); txt(g, "DESCLASSIFICADA", w / 2, h / 2 + 4, 62, "#101218", 700); })); rx.dt.position.set(0, 0.55, 2.2); rx.dt.visible = false; F.add(rx.dt);
    const luz = new THREE.PointLight(0xA8F27A, 12, 20, 1.6); luz.position.set(0, 6, 5); F.add(luz);
  }

  // ===== G: habilitacao =====
  const hb = {}; { const H = R.habil; H.add(box(16, 0.2, 12, 0xC9A57E, 0, -0.1, 0)); H.add(box(16, 6, 0.3, P.parede2, 0, 3, -4));
    const m = mesa(4.2, 2.2, P.madeira); m.position.set(0, 0, 0); H.add(m);
    const pasta = grp(0, 0.82, 0.1); H.add(pasta); pasta.add(box(3.0, 0.04, 2.0, 0x2F5242, -0.05, 0, 0)); const capa = box(1.5, 0.04, 2.0, P.flo, 0.75, 0.02, 0); pasta.add(capa);
    const ttl = tex(512, 160, (g, w, h) => { txt(g, "HABILITAÇÃO", w / 2, h / 2, 70, "#A8F27A", 700); }); const tp = placa(1.4, 0.44, ttl); tp.rotation.x = -Math.PI / 2; tp.position.set(-0.8, 0.03, -0.75); pasta.add(tp);
    hb.docs = []; const nomes = [["HABILITAÇÃO", "JURÍDICA"], ["HABILITAÇÃO", "TÉCNICA"], ["FISCAL E", "TRABALHISTA"], ["ECONÔMICO-", "FINANCEIRA"]];
    nomes.forEach((n, i) => { const t = tex(512, 660, (g, w, h) => { g.fillStyle = "#FFFFFF"; g.fillRect(0, 0, w, h); g.fillStyle = "#243D32"; g.fillRect(0, 0, w, 150); txt(g, n[0], w / 2, 58, 56, "#FFFFFF", 700); txt(g, n[1], w / 2, 116, 40, "#A8F27A", 600); g.fillStyle = "#C9D1CC"; for (let k = 0; k < 9; k++) g.fillRect(50, 210 + k * 44, k % 3 === 2 ? 260 : 412, 16); });
      const d = grp(); d.add(box(1.25, 0.02, 1.6, 0xFFFFFF, 0, 0, 0)); const tp2 = placa(1.25, 1.6, t); tp2.rotation.x = -Math.PI / 2; tp2.position.y = 0.025; d.add(tp2); d.visible = false; H.add(d); hb.docs.push(d); });
    // carimbo
    hb.car = grp(); hb.car.add(cyl(0.45, 0.5, 0.25, P.flo, 0, 0.12, 0, 18)); hb.car.add(cyl(0.12, 0.14, 0.7, P.madeiraEsc, 0, 0.6, 0, 10)); hb.car.add(sph(0.22, P.madeiraEsc, 0, 1.0, 0, 10)); H.add(hb.car); hb.car.visible = false;
    hb.tinta = placa(1.3, 0.5, tex(520, 200, (g, w, h) => { g.strokeStyle = "#2F7A3F"; g.lineWidth = 12; rr(g, 12, 12, w - 24, h - 24, 30); g.stroke(); txt(g, "HABILITADA", w / 2, h / 2 + 4, 84, "#2F7A3F", 700); })); hb.tinta.rotation.x = -Math.PI / 2; hb.tinta.rotation.z = 0.12; H.add(hb.tinta); hb.tinta.visible = false;
    const pl = planta(1.5); pl.position.set(-5, 0, -3); H.add(pl); const luz = new THREE.PointLight(0xFFE7B8, 8, 12, 1.5); luz.position.set(0, 4.4, 1.5); H.add(luz);
  }

  // ---------- homologacao: documento grande e carimbo na praca da prefeitura
  const hm = {}; { const A = R.cidade; hm.doc = grp(0, 0.2, 6.3); A.add(hm.doc); hm.doc.add(box(4.4, 0.08, 5.6, 0xFFFFFF, 0, 0, 0));
    const t = tex(640, 820, (g, w, h) => { g.fillStyle = "#FFFFFF"; g.fillRect(0, 0, w, h); g.fillStyle = "#243D32"; g.fillRect(0, 0, w, 130); txt(g, "RESULTADO", w / 2, 66, 64, "#FFFFFF", 700); g.fillStyle = "#C9D1CC"; for (let k = 0; k < 7; k++) g.fillRect(60, 190 + k * 50, k % 3 === 2 ? 300 : 520, 18); });
    const p = placa(4.4, 5.6, t); p.rotation.x = -Math.PI / 2; p.position.y = 0.05; hm.doc.add(p); hm.doc.visible = false;
    hm.tinta = placa(4.0, 2.0, tex(800, 400, (g, w, h) => { g.strokeStyle = "#2F7A3F"; g.lineWidth = 18; rr(g, 16, 16, w - 32, h - 32, 50); g.stroke(); txt(g, "HOMOLOGADO", w / 2, 150, 104, "#2F7A3F", 700); txt(g, "R$ 438.000", w / 2, 290, 96, "#2F7A3F", 700); })); hm.tinta.rotation.x = -Math.PI / 2; hm.tinta.rotation.z = -0.08; hm.tinta.position.set(0, 0.32, 6.2); A.add(hm.tinta); hm.tinta.visible = false;
    hm.car = grp(); hm.car.add(cyl(1.4, 1.5, 0.6, P.flo, 0, 0.3, 0, 22)); hm.car.add(cyl(0.3, 0.35, 2.0, P.madeiraEsc, 0, 1.6, 0, 12)); hm.car.add(sph(0.6, P.madeiraEsc, 0, 2.8, 0, 12)); A.add(hm.car); hm.car.visible = false;
  }

  // ===== #4: a trilha do pagamento (cinco portoes) =====
  const tp = { gates: [] }; { const T = R.trilha; T.add(box(70, 0.3, 30, 0x16201B, 14, -0.15, 0));
    for (let x = -20; x <= 48; x += 1.5) T.add(box(0.03, 0.01, 30, P.lim, x, 0.006, 0, { transparent: true, opacity: 0.12 }));
    T.add(box(46, 0.05, 4.2, 0x2B3138, 14, 0.025, 0)); for (let x = -8; x <= 36; x += 2.2) T.add(box(1.1, 0.012, 0.14, 0xF4F6F9, x, 0.056, 0, { transparent: true, opacity: 0.55 }));
    const G5 = [["1", "CONTRATO"], ["2", "EMPENHO"], ["3", "ENTREGA"], ["4", "RECEBIMENTO"], ["5", "LIQUIDAÇÃO E PAGAMENTO"]];
    G5.forEach(([n, t1], i) => { const x = i * 7; const g = grp(x, 0, 0); T.add(g);
      for (const dz of [-2.6, 2.6]) g.add(box(0.4, 4.2, 0.4, 0x3A4048, 0, 2.1, dz)); g.add(box(5.6, 0.5, 0.5, 0x26332D, 0, 4.45, 0));
      const fita = box(5.62, 0.08, 0.08, P.lim, 0, 4.18, 0.27, { emissive: P.lim, emissiveIntensity: 0.15 }); g.add(fita);
      const pl = placa(5.2, 1.3, tex(1040, 260, (gg, w, h) => { gg.fillStyle = "rgba(16,18,24,0.94)"; rr(gg, 4, 4, w - 8, h - 8, 40); gg.fill(); gg.strokeStyle = "#A8F27A"; gg.lineWidth = 6; rr(gg, 8, 8, w - 16, h - 16, 36); gg.stroke(); txt(gg, n, 80, h / 2 + 6, 140, "#A8F27A", 700); txt(gg, t1, 170, h / 2 + 4, t1.length > 14 ? 54 : 78, "#F4F6F9", 700, "left"); }));
      pl.position.set(0, 5.45, 0.3); g.add(pl); tp.gates.push({ g, fita, x }); });
    const mk = (w, h, fn) => { const t_ = tex(Math.round(w * 300), Math.round(h * 300), () => {}); const p_ = placa(w, h, t_); return { p: p_, t: t_, fn }; };
    // 1 contrato com assinatura
    tp.ct = mk(1.8, 2.4); tp.ct.p.position.set(3, 1.8, -3.6); T.add(tp.ct.p);
    tp.caneta = grp(0, 0, -3.5); T.add(tp.caneta); { const c = cyl(0.05, 0.05, 0.9, 0x101218, 0, 0.45, 0, 8); c.rotation.z = 0.5; tp.caneta.add(c); }
    // 2 cofre e moedas
    { const g = grp(10, 0, -4.2); T.add(g); tp.cofre = g; g.add(box(2.2, 2.2, 1.6, 0x3A4048, 0, 1.1, 0)); tp.porta = grp(-1.1, 1.1, 0.81); g.add(tp.porta); tp.porta.add(box(2.0, 2.0, 0.08, 0x59616E, 1.0, 0, 0.04)); const ro = cyl(0.32, 0.32, 0.08, 0xC9CDD6, 1.4, 0, 0.12, 16); ro.rotation.x = Math.PI / 2; tp.porta.add(ro);
      tp.moedas = []; for (let k = 0; k < 12; k++) { const m = cyl(0.26, 0.26, 0.07, 0xD9B44A, (k % 3 - 1) * 0.6, 0.045 + Math.floor(k / 3) * 0.08, 1.5, 18, { emissive: 0x6A5410, emissiveIntensity: 0.3 }); g.add(m); tp.moedas.push(m); }
      tp.emp = placa(2.8, 0.9, tex(840, 270, (gg, w, h) => { gg.fillStyle = "#F4F6F9"; rr(gg, 4, 4, w - 8, h - 8, 30); gg.fill(); txt(gg, "NOTA DE EMPENHO", w / 2, 80, 50, "#59616E", 700); txt(gg, "R$ 438.000 reservados", w / 2, 180, 64, "#243D32", 700); })); tp.emp.position.set(0, 2.85, 0.4); g.add(tp.emp); }
    // 3 caminhao e calendario de 30 dias
    tp.cam = K.caminhao({ gaiola: false, cor: 0x243D32, cab: 0x59616E }); tp.cam.scale.setScalar(0.7); T.add(tp.cam);
    tp.cal = mk(2.4, 2.1); tp.cal.p.position.set(14 + 3.6, 3.5, -3.4); T.add(tp.cal.p);
    // 4 recebimento: caixas, fiscal e carimbos
    tp.caixas = []; for (let k = 0; k < 6; k++) { const c = box(0.8, 0.6, 0.8, 0xC9A27A, 24 - 1.0 + (k % 3) * 0.85, 0.3 + Math.floor(k / 3) * 0.61, -3.6); T.add(c); tp.caixas.push(c); }
    tp.fiscal = gente({ camisa: 0xF4F6F9, calca: 0x2D3640, pele: P.pele[1], cabelo: P.cabelo[1], gravata: 0x243D32, oculos: true }); tp.fiscal.position.set(24 + 2.0, 0, -2.6); tp.fiscal.rotation.y = -0.6; tp.fiscal.userData.y0 = 0; T.add(tp.fiscal);
    const selo = (t1, cor) => placa(2.0, 0.6, tex(600, 180, (gg, w, h) => { gg.fillStyle = "rgba(16,18,24,0.9)"; rr(gg, 6, 6, w - 12, h - 12, 30); gg.fill(); gg.strokeStyle = cor; gg.lineWidth = 12; rr(gg, 12, 12, w - 24, h - 24, 26); gg.stroke(); txt(gg, t1, w / 2, h / 2 + 3, 70, cor, 700); }));
    tp.prov = selo("PROVISÓRIO", "#F2C94C"); tp.prov.position.set(24 - 0.15, 2.0, -3.1); T.add(tp.prov); tp.def = selo("DEFINITIVO", "#A8F27A"); tp.def.position.set(24 - 0.15, 2.75, -3.05); T.add(tp.def);
    tp.gar = placa(2.4, 2.4, tex(500, 500, (gg, w, h) => { gg.fillStyle = "#243D32"; gg.beginPath(); gg.moveTo(w / 2, 20); gg.lineTo(w - 40, 90); gg.lineTo(w - 60, 300); gg.lineTo(w / 2, h - 20); gg.lineTo(60, 300); gg.lineTo(40, 90); gg.closePath(); gg.fill(); gg.strokeStyle = "#A8F27A"; gg.lineWidth = 14; gg.stroke(); txt(gg, "GARANTIA", w / 2, 190, 66, "#F4F6F9", 700); txt(gg, "12", w / 2, 300, 120, "#A8F27A", 700); txt(gg, "MESES", w / 2, 390, 56, "#F4F6F9", 700); }));
    tp.gar.position.set(24, 3.4, -2.9); T.add(tp.gar);
    // 5 liquidacao e fila do pagamento
    tp.nf = mk(1.4, 1.8); tp.nf.p.position.set(31 - 2.2, 2.5, -3.6); T.add(tp.nf.p); tp.tr = mk(1.4, 1.8); tp.tr.p.position.set(31 - 0.6, 2.5, -3.5); T.add(tp.tr.p);
    tp.liq = selo("LIQUIDADO", "#A8F27A"); tp.liq.position.set(31 - 1.4, 3.75, -3.3); T.add(tp.liq);
    tp.janela = placa(2.2, 1.0, tex(660, 300, (gg, w, h) => { gg.fillStyle = "#F4F6F9"; rr(gg, 4, 4, w - 8, h - 8, 30); gg.fill(); txt(gg, "PAGAMENTO", w / 2, 110, 70, "#243D32", 700); txt(gg, "ordem cronológica", w / 2, 210, 48, "#59616E", 600); })); tp.janela.position.set(31 + 3.4, 2.6, -3.0); T.add(tp.janela);
    tp.fila = []; for (let k = 0; k < 5; k++) { const nosso = k === 2; const t_ = tex(220, 260, (gg, w, h) => { gg.fillStyle = nosso ? "#A8F27A" : "#F4F6F9"; rr(gg, 6, 6, w - 12, h - 12, 26); gg.fill(); gg.fillStyle = nosso ? "#243D32" : "#C9D1CC"; for (let j = 0; j < 4; j++) gg.fillRect(36, 120 + j * 30, j === 3 ? 80 : 148, 12); txt(gg, nosso ? "SUA" : String(5 - k).padStart(2, "0"), w / 2, 70, nosso ? 54 : 70, "#101218", 700); });
      const p_ = placa(0.75, 0.9, t_); T.add(p_); tp.fila.push(p_); }
    tp.conta = mk(2.8, 1.2); tp.conta.p.position.set(31 + 3.4, 0.9, -2.6); T.add(tp.conta.p);
    const amb = new THREE.PointLight(0xA8F27A, 10, 40, 1.4); amb.position.set(10, 8, 9); T.add(amb); const amb2 = new THREE.PointLight(0xC8F7A8, 8, 40, 1.4); amb2.position.set(26, 8, 9); T.add(amb2); }
  function pintaContrato(t_, prog) { retex(t_, (g, w, h) => { g.fillStyle = "#FFFFFF"; rr(g, 4, 4, w - 8, h - 8, 26); g.fill(); g.fillStyle = "#243D32"; rr(g, 4, 4, w - 8, 120, 26); g.fill(); g.fillRect(4, 80, w - 8, 44); txt(g, "CONTRATO", w / 2, 68, 66, "#FFFFFF", 700);
      g.fillStyle = "#C9D1CC"; for (let k = 0; k < 8; k++) g.fillRect(40, 170 + k * 46, k % 3 === 2 ? 240 : 450, 16); txt(g, "R$ 438.000", w / 2, 560, 60, "#243D32", 700);
      g.strokeStyle = "#101218"; g.lineWidth = 3; g.beginPath(); g.moveTo(80, 650); g.lineTo(460, 650); g.stroke(); if (prog > 0) { g.strokeStyle = "#243D32"; g.lineWidth = 7; g.beginPath(); const n = Math.round(60 * prog); for (let k = 0; k <= n; k++) { const x = 90 + k * 6, y = 625 + Math.sin(k * 0.55) * 14 * Math.sin(k * 0.13); k ? g.lineTo(x, y) : g.moveTo(x, y); } g.stroke(); } }); }
  function pintaCal(t_, n) { retex(t_, (g, w, h) => { g.fillStyle = "#F4F6F9"; rr(g, 4, 4, w - 8, h - 8, 26); g.fill(); g.fillStyle = "#243D32"; rr(g, 4, 4, w - 8, 110, 26); g.fill(); g.fillRect(4, 70, w - 8, 44); txt(g, "PRAZO DE ENTREGA", w / 2, 64, 46, "#FFFFFF", 700);
      for (let k = 0; k < 30; k++) { const c = k % 6, r = Math.floor(k / 6); const x = 40 + c * 108, y = 150 + r * 92; g.fillStyle = k < n ? "#3E8E4F" : "#DDE3DE"; rr(g, x, y, 92, 76, 12); g.fill(); txt(g, String(k + 1), x + 46, y + 40, 36, k < n ? "#FFFFFF" : "#59616E", 700); } }); }
  function pintaDocP(t_, titulo, linha) { retex(t_, (g, w, h) => { g.fillStyle = "#FFFFFF"; rr(g, 4, 4, w - 8, h - 8, 24); g.fill(); g.fillStyle = "#59616E"; rr(g, 4, 4, w - 8, 96, 24); g.fill(); g.fillRect(4, 60, w - 8, 40); txt(g, titulo, w / 2, 56, 44, "#FFFFFF", 700); g.fillStyle = "#C9D1CC"; for (let k = 0; k < 6; k++) g.fillRect(30, 140 + k * 46, k % 3 === 2 ? 160 : 330, 14); txt(g, linha, w / 2, h - 60, 40, "#243D32", 700); }); }
  function pintaConta(t_, v) { retex(t_, (g, w, h) => { g.fillStyle = "#101218"; rr(g, 4, 4, w - 8, h - 8, 30); g.fill(); g.strokeStyle = "#A8F27A"; g.lineWidth = 6; rr(g, 8, 8, w - 16, h - 16, 26); g.stroke(); txt(g, "CONTA DA EMPRESA", w / 2, 90, 50, "#B8C5BC", 600); txt(g, "R$ " + Math.round(v).toLocaleString("pt-BR"), w / 2, 240, 100, v > 0 ? "#A8F27A" : "#F4F6F9", 700); }); }

  // ===== #3: balao do pulpito 02 na arena =====
  const r3 = {}; { const D = R.arena; const a = (-60 + 1 * 20) * Math.PI / 180;
    r3.balao = placa(3.6, 1.5, tex(720, 300, (g, w, h) => { g.fillStyle = "#F4F6F9"; rr(g, 6, 6, w - 12, h - 70, 40); g.fill(); g.beginPath(); g.moveTo(120, h - 66); g.lineTo(160, h - 6); g.lineTo(200, h - 66); g.fill();
      txt(g, "EMPRESA 02", 50, 70, 40, "#59616E", 700, "left"); txt(g, "Tenho intenção", 50, 140, 56, "#101218", 700, "left"); txt(g, "de recorrer.", 50, 200, 56, "#101218", 700, "left"); }));
    r3.balao.position.set(Math.sin(a) * 9.5 + 1.2, 3.7, Math.cos(a) * 9.5 - 3.2 - 0.6); r3.balao.rotation.y = a + Math.PI; D.add(r3.balao); r3.balao.visible = false; }

  // ===== #3: o caminho do recurso (tabuleiro de estacoes) =====
  const rt = { est: [], linhas: [] }; { const T = R.rito; T.add(box(60, 0.3, 30, 0x16201B, 12, -0.15, 0));
    for (let x = -16; x <= 44; x += 1.5) T.add(box(0.03, 0.01, 30, P.lim, x, 0.006, 0, { transparent: true, opacity: 0.14 }));
    const E5 = [["1", "INTENÇÃO", "na sessão"], ["2", "RAZÕES", "3 dias úteis"], ["3", "CONTRARRAZÕES", "3 dias úteis"], ["4", "PREGOEIRO REVÊ", "3 dias úteis"], ["5", "AUTORIDADE SUPERIOR", "até 10 dias úteis"]];
    const AL = [0, 0, 0, 0.6, 1.4];
    E5.forEach(([n, t1, t2], i) => { const x = i * 6; const h = 0.3 + AL[i]; const g = grp(x, 0, 0); T.add(g);
      const base = cyl(1.9, 2.0, h, 0x26332D, 0, h / 2, 0, 28); g.add(base); const aro = new THREE.Mesh(new THREE.TorusGeometry(1.93, 0.06, 8, 48), mat(P.lim, { emissive: P.lim, emissiveIntensity: 0.2 })); aro.rotation.x = Math.PI / 2; aro.position.y = h + 0.02; g.add(aro);
      const pl = placa(3.6, 1.25, tex(720, 250, (gg, w, hh) => { gg.fillStyle = "rgba(16,18,24,0.92)"; rr(gg, 4, 4, w - 8, hh - 8, 36); gg.fill(); gg.strokeStyle = "#A8F27A"; gg.lineWidth = 6; rr(gg, 8, 8, w - 16, hh - 16, 32); gg.stroke();
        txt(gg, n, 70, hh / 2 + 4, 120, "#A8F27A", 700); txt(gg, t1, 150, 96, t1.length > 14 ? 40 : (t1.length > 9 ? 48 : 62), "#F4F6F9", 700, "left"); txt(gg, t2, 150, 178, 50, "#B8C5BC", 500, "left"); }));
      pl.position.set(0, h + 3.3, -1.6); g.add(pl); g.add(box(0.08, 3.0, 0.08, 0x59616E, -1.4, h + 1.5, -1.65)); g.add(box(0.08, 3.0, 0.08, 0x59616E, 1.4, h + 1.5, -1.65));
      const dias = []; const nd = i === 0 ? 0 : (i === 4 ? 10 : 3); for (let k = 0; k < nd; k++) { const c = k % 5, r = Math.floor(k / 5); const d = box(0.42, 0.08, 0.42, 0x3A4A42, -1.0 + c * 0.5 + (nd === 3 ? 0.5 : 0), h + 0.04 + 0.006, 1.15 + r * 0.5); g.add(d); dias.push(d); }
      rt.est.push({ g, h, aro, dias, x }); });
    for (let i = 0; i < 5; i++) { const ln = box(2.2, 0.05, 0.22, P.lim, i * 6 + 3, 0.03, 0, { emissive: P.lim, emissiveIntensity: 0.9 }); ln.geometry.translate(1.1, 0, 0); ln.position.x = i * 6 + 1.9; T.add(ln); rt.linhas.push(ln); }
    // estacao 1: relogio e porta da preclusao
    { const g = rt.est[0].g; const rel = tex(256, 256, () => {}); rt.relTex = rel; const rp = placa(1.3, 1.3, rel); rp.position.set(-0.6, 1.4, 0.2); g.add(rp);
      const fr = grp(0.9, 0.3, 0.3); g.add(fr); fr.add(box(0.1, 2.2, 0.12, 0x59616E, -0.55, 1.1, 0)); fr.add(box(0.1, 2.2, 0.12, 0x59616E, 0.55, 1.1, 0)); fr.add(box(1.2, 0.1, 0.12, 0x59616E, 0, 2.22, 0));
      rt.porta = grp(-0.5, 0, 0.0); fr.add(rt.porta); rt.porta.add(box(0.98, 2.1, 0.06, 0xFF6B5B, 0.5, 1.07, 0)); rt.portaTxt = placa(0.9, 0.3, tex(300, 100, (gg, w, h) => { txt(gg, "PRECLUSÃO", w / 2, h / 2, 46, "#FFFFFF", 700); })); rt.portaTxt.position.set(0.5, 1.3, 0.04); rt.porta.add(rt.portaTxt); }
    // estacao 2 e 3: documentos razoes (vermelho) e contrarrazoes (verde)
    const docEm = (i, titulo, cor) => { const g = rt.est[i].g; const t_ = tex(420, 560, () => {}); const p_ = placa(1.25, 1.66, t_); p_.position.set(0, 1.3, 0.1); p_.rotation.y = (i === 1 ? 0.18 : -0.18); g.add(p_); return { p: p_, t: t_, titulo, cor }; };
    rt.raz = docEm(1, "RAZÕES", "#E0453A"); rt.con = docEm(2, "CONTRARRAZÕES", "#3E8E4F");
    // estacao 4 e 5: figuras (pregoeiro e autoridade)
    rt.preg = gente({ camisa: 0x2D3640, calca: P.gra2, pele: P.pele[2], cabelo: P.cabelo[2], gravata: P.lim, oculos: false }); rt.preg.position.set(0, rt.est[3].h + 0.012, 0); rt.preg.userData.y0 = rt.preg.position.y; rt.est[3].g.add(rt.preg);
    rt.aut = gente({ camisa: 0x1C2430, calca: 0x1C2430, pele: P.pele[0], cabelo: P.cabelo[1], gravata: 0xC9CDD6, oculos: true }); rt.aut.position.set(0, rt.est[4].h + 0.012, 0); rt.aut.userData.y0 = rt.aut.position.y; rt.est[4].g.add(rt.aut);
    // pedestal do contrato, com cadeado
    { const g = grp(31, 0, 0); T.add(g); rt.ped = g; g.add(box(2.2, 1.1, 2.2, 0x26332D, 0, 0.55, 0)); g.add(box(2.3, 0.06, 2.3, P.lim, 0, 1.13, 0, { emissive: P.lim, emissiveIntensity: 0.4 }));
      const ct = placa(1.5, 2.0, tex(450, 600, (gg, w, h) => { gg.fillStyle = "#FFFFFF"; rr(gg, 4, 4, w - 8, h - 8, 26); gg.fill(); gg.fillStyle = "#243D32"; rr(gg, 4, 4, w - 8, 110, 26); gg.fill(); gg.fillRect(4, 70, w - 8, 44); txt(gg, "CONTRATO", w / 2, 64, 58, "#FFFFFF", 700); gg.fillStyle = "#C9D1CC"; for (let k = 0; k < 7; k++) gg.fillRect(40, 170 + k * 50, k % 3 === 2 ? 200 : 370, 16); txt(gg, "R$ 438.000", w / 2, h - 60, 54, "#243D32", 700); }));
      ct.position.set(0, 2.3, 0); g.add(ct); rt.cad = grp(0, 2.0, 0.25); g.add(rt.cad); rt.cad.add(box(0.9, 0.7, 0.3, 0xC9A23A, 0, 0, 0, { emissive: 0x5A4210, emissiveIntensity: 0.3 }));
      rt.arco = grp(0, 0.35, 0); rt.cad.add(rt.arco); for (const sx of [-1, 1]) rt.arco.add(box(0.1, 0.5, 0.1, 0xC9CDD6, sx * 0.28, 0.25, 0)); rt.arco.add(box(0.66, 0.1, 0.1, 0xC9CDD6, 0, 0.5, 0));
      const sp = placa(1.4, 0.36, tex(420, 110, (gg, w, h) => { gg.fillStyle = "#F2C94C"; rr(gg, 4, 4, w - 8, h - 8, 30); gg.fill(); txt(gg, "SUSPENSO", w / 2, h / 2 + 2, 62, "#101218", 700); })); sp.position.set(0, -0.62, 0.16); rt.cad.add(sp);
      rt.homol = placa(1.3, 0.45, tex(520, 180, (gg, w, h) => { gg.strokeStyle = "#2F7A3F"; gg.lineWidth = 12; rr(gg, 12, 12, w - 24, h - 24, 30); gg.stroke(); txt(gg, "HOMOLOGADO", w / 2, h / 2 + 4, 58, "#2F7A3F", 700); })); rt.homol.position.set(0, 1.75, 0.02); rt.homol.rotation.z = 0.12; g.add(rt.homol); rt.homol.visible = false;
      const amp = grp(1.6, 1.16, 0.6); g.add(amp); rt.amp = amp; amp.add(cyl(0.3, 0.3, 0.06, 0x8A6A3A, 0, 0, 0, 14)); amp.add(cyl(0.3, 0.3, 0.06, 0x8A6A3A, 0, 1.0, 0, 14)); amp.add(cyl(0.26, 0.04, 0.48, 0xE8E2D2, 0, 0.06, 0, 14, { transparent: true, opacity: 0.6 })); amp.add(cyl(0.04, 0.26, 0.48, 0xE8E2D2, 0, 0.53, 0, 14, { transparent: true, opacity: 0.6 })); }
    // a figura 02, no comeco do caminho
    rt.f02 = gente({ camisa: 0x8A939E, calca: 0x59616E, cor_rosto: 0x9AA3AD, cabelo: 0x59616E, sem_rosto: true }); rt.f02.position.set(-4.2, 0, 1.0); rt.f02.rotation.y = 0.5; rt.f02.userData.y0 = 0; T.add(rt.f02);
    const m02 = placa(0.62, 0.62, tex(256, 256, (gg, w, h) => { gg.fillStyle = "#0E1A14"; gg.beginPath(); gg.arc(w / 2, h / 2, 118, 0, 6.3); gg.fill(); gg.strokeStyle = "#59616E"; gg.lineWidth = 12; gg.stroke(); txt(gg, "02", w / 2, h / 2 + 4, 120, "#F4F6F9", 700); })); m02.position.set(-4.2 + 0.0, 2.45, 1.36); m02.rotation.y = 0.5; T.add(m02);
    const amb = new THREE.PointLight(0xA8F27A, 10, 40, 1.4); amb.position.set(12, 8, 8); T.add(amb); const amb2 = new THREE.PointLight(0xC8F7A8, 8, 30, 1.4); amb2.position.set(28, 7, 7); T.add(amb2); }
  function pintaDoc(d, prog, carimbo) { retex(d.t, (g, w, h) => { g.fillStyle = "#FFFFFF"; rr(g, 4, 4, w - 8, h - 8, 26); g.fill(); g.fillStyle = d.cor; rr(g, 4, 4, w - 8, 100, 26); g.fill(); g.fillRect(4, 60, w - 8, 44);
      txt(g, d.titulo, w / 2, 58, d.titulo.length > 8 ? 42 : 56, "#FFFFFF", 700); g.fillStyle = "#C9D1CC"; const n = Math.round(9 * prog); for (let k = 0; k < n; k++) g.fillRect(36, 150 + k * 42, k % 3 === 2 ? 190 : 340, 15);
      if (carimbo) { g.save(); g.translate(w / 2, h * 0.62); g.rotate(-0.2); g.strokeStyle = "#E0453A"; g.lineWidth = 12; rr(g, -170, -60, 340, 120, 24); g.stroke(); txt(g, "NEGADO", 0, 4, 76, "#E0453A", 700); g.restore(); } }); }

  // ===== #3: a balanca das razoes =====
  const bl = { fichas: [] }; { const B = R.balanca; B.add(box(34, 0.3, 30, 0x16201B, 0, -0.15, 0)); for (let x = -16; x <= 16; x += 1.5) B.add(box(0.03, 0.01, 30, P.lim, x, 0.006, 0, { transparent: true, opacity: 0.14 }));
    B.add(box(2.4, 0.3, 1.6, 0x3A4048, 0, 0.15, 0)); B.add(cyl(0.14, 0.18, 4.4, 0xC9CDD6, 0, 2.5, 0, 12)); B.add(sph(0.28, P.lim, 0, 4.75, 0, 12, { emissive: P.lim, emissiveIntensity: 0.6 }));
    bl.viga = grp(0, 4.6, 0); B.add(bl.viga); bl.viga.add(box(7.2, 0.16, 0.2, 0xC9CDD6, 0, 0, 0)); bl.pratos = [];
    for (const sx of [-1, 1]) { const pg = grp(sx * 3.3, 0, 0); bl.viga.add(pg); for (const dz of [-0.5, 0.5]) pg.add(cyl(0.015, 0.015, 1.6, 0x8A939E, 0, -0.82, dz, 6)); const pr = grp(0, -1.65, 0); pg.add(pr); pr.add(cyl(1.0, 0.85, 0.1, 0xC9CDD6, 0, 0, 0, 22));
      const d = sx < 0 ? { titulo: "RAZÕES", cor: "#E0453A", t: tex(420, 560, () => {}) } : { titulo: "CONTRARRAZÕES", cor: "#3E8E4F", t: tex(420, 560, () => {}) }; const dp = placa(1.6, 2.13, d.t); dp.position.set(0, 1.17, 0); pr.add(dp); bl.pratos.push({ pg, pr, d }); }
    bl.chips = []; [["Propostas: 10/11", -0.3], ["FGTS venceu: 12/11", 0.7], ["Lei 14.133, art. 64", 1.7]].forEach(([t1, dy], k) => { const c = placa(3.2, 0.76, tex(640, 150, (g, w, h) => { g.fillStyle = "#A8F27A"; rr(g, 4, 4, w - 8, h - 8, 70); g.fill(); txt(g, t1, w / 2, h / 2 + 3, 56, "#101218", 700); })); c.position.set(2.6, 5.3 + dy, 0.6); B.add(c); c.visible = false; bl.chips.push(c); });
    const NOMES = ["REGRA", "DOCUMENTO", "DATA", "PRAZO"]; NOMES.forEach((n, k) => { const t_ = tex(400, 400, () => {}); const p_ = placa(1.45, 1.45, t_); p_.position.set(-2.4 + k * 1.6, 1.4, 5.2); B.add(p_); bl.fichas.push({ p: p_, t: t_, n }); });
    const amb = new THREE.PointLight(0xA8F27A, 12, 30, 1.4); amb.position.set(0, 8, 6); B.add(amb); }
  function pintaFicha(f, on) { retex(f.t, (g, w, h) => { g.fillStyle = on ? "#A8F27A" : "#26332D"; rr(g, 8, 8, w - 16, h - 16, 60); g.fill(); g.strokeStyle = on ? "#101218" : "#59616E"; g.lineWidth = 10; rr(g, 20, 20, w - 40, h - 40, 50); g.stroke();
      const ic = { REGRA: "§", DOCUMENTO: "▤", DATA: "31", PRAZO: "⧗" }[f.n]; txt(g, ic, w / 2, 170, 150, on ? "#101218" : "#59616E", 700); txt(g, f.n, w / 2, 320, f.n.length > 6 ? 54 : 66, on ? "#101218" : "#B8C5BC", 700); }); }

  // ===== #2: documento inabilitado na mesa do pregoeiro e certidao FGTS flutuando na arena =====
  const ar2 = {}; { const D = R.arena;
    ar2.doc = grp(0, 1.12, -5.95); D.add(ar2.doc); ar2.doc.add(box(1.2, 0.02, 0.85, 0xFFFFFF, 0, 0, 0));
    const dt = tex(480, 340, (g, w, h) => { g.fillStyle = "#FFFFFF"; g.fillRect(0, 0, w, h); g.fillStyle = "#C9D1CC"; for (let k = 0; k < 6; k++) g.fillRect(40, 40 + k * 44, k % 3 === 2 ? 220 : 400, 16); });
    const dp = placa(1.2, 0.85, dt); dp.rotation.x = -Math.PI / 2; dp.position.y = 0.02; ar2.doc.add(dp);
    ar2.selo = placa(1.0, 0.36, tex(520, 180, (g, w, h) => { g.strokeStyle = "#E0453A"; g.lineWidth = 14; rr(g, 10, 10, w - 20, h - 20, 26); g.stroke(); txt(g, "INABILITADA", w / 2, h / 2 + 4, 62, "#E0453A", 700); }));
    ar2.selo.rotation.x = -Math.PI / 2; ar2.selo.rotation.z = 0.12; ar2.selo.position.y = 0.035; ar2.doc.add(ar2.selo); ar2.doc.visible = false;
    ar2.fgtsTex = tex(600, 760, () => {}); ar2.fgts = placa(1.6, 2.03, ar2.fgtsTex); ar2.fgts.position.set(0, 2.9, -3.6); D.add(ar2.fgts); ar2.fgts.visible = false; }
  function pintaCertidao(t_, nome, nivel, estado) { retex(t_, (g, w, h) => { g.fillStyle = "#FFFFFF"; rr(g, 6, 6, w - 12, h - 12, 36); g.fill(); g.fillStyle = "#243D32"; rr(g, 6, 6, w - 12, 150, 36); g.fill(); g.fillRect(6, 100, w - 12, 56);
      txt(g, "CERTIDÃO", w / 2, 58, 40, "#B8C5BC", 600); txt(g, nome, w / 2, 112, nome.length > 9 ? 50 : 62, "#FFFFFF", 700);
      const cor = estado === "vencida" ? "#E0453A" : (nivel < 0.2 ? "#E0A33A" : "#3E8E4F"); const bx = w * 0.3, bw = w * 0.4, by = 210, bh = h - 400;
      g.fillStyle = "#D8E0D9"; rr(g, bx + bw * 0.3, by - 22, bw * 0.4, 30, 8); g.fill(); g.strokeStyle = "#59616E"; g.lineWidth = 10; rr(g, bx, by, bw, bh, 22); g.stroke();
      const fh = Math.max(0, Math.min(1, nivel)) * (bh - 24); g.fillStyle = cor; rr(g, bx + 12, by + bh - 12 - fh, bw - 24, Math.max(fh, 1), 12); g.fill();
      txt(g, estado === "vencida" ? "VENCIDA" : (estado === "ok" ? "VÁLIDA" : (estado === "atual" ? "ATUALIZADA" : "")), w / 2, h - 120, 52, cor, 700); }); }

  // ===== #2: a torre da habilitacao (quatro andares em corte) =====
  const tr = { andares: [], certs: [] }; { const T = R.torre; const FH = 3.3, LW = 8.4, LD = 4.6;
    const piso = box(30, 0.3, 24, 0x16201B, 0, -0.15, 0); T.add(piso);
    for (let x = -14; x <= 14; x += 1.5) T.add(box(0.03, 0.01, 24, P.lim, x, 0.006, 0, { transparent: true, opacity: 0.18 }));
    const nomes = ["JURÍDICA", "TÉCNICA", "FISCAL E TRABALHISTA", "ECONÔMICO-FINANCEIRA"], pergs = ["Existe e pode fazer isso?", "Já fez isso antes?", "Está em dia?", "Aguenta o contrato?"];
    for (let i = 0; i < 4; i++) { const y = i * FH; const g = grp(0, y, 0); T.add(g);
      g.add(box(LW, 0.24, LD, 0x2A3530, 0, -0.12, 0)); // laje (topo em y)
      g.add(box(LW, FH - 0.02, 0.2, [0x1E2A24, 0x22302A, 0x1E2A24, 0x22302A][i], 0, FH / 2, -LD / 2 + 0.1)); // fundo
      for (const sx of [-1, 1]) g.add(box(0.2, FH - 0.02, LD, 0x26332D, sx * (LW / 2 - 0.1), FH / 2, 0));
      const fita = box(LW + 0.02, 0.07, 0.07, P.lim, 0, -0.12, LD / 2 + 0.03, { emissive: P.lim, emissiveIntensity: 0.15 }); g.add(fita);
      const rot = placa(4.6, 0.9, tex(920, 180, (gg, w, h) => { gg.fillStyle = "rgba(16,18,24,0.0)"; gg.fillRect(0, 0, w, h); txt(gg, String(i + 1), 70, 92, 110, "#A8F27A", 700); txt(gg, nomes[i], 150, 64, nomes[i].length > 16 ? 50 : 62, "#F4F6F9", 700, "left"); txt(gg, pergs[i], 150, 138, 44, "#B8C5BC", 500, "left"); }));
      rot.position.set(-1.6, FH - 0.62, -LD / 2 + 0.215); g.add(rot);
      const luz = new THREE.PointLight(0xC8F7A8, 0, 7, 1.6); luz.position.set(0, FH - 0.5, 0.8); g.add(luz);
      const veu = new THREE.Mesh(new THREE.PlaneGeometry(LW - 0.4, FH - 0.3), basic(0x0B0F0D, { transparent: true, opacity: 0 })); veu.position.set(0, FH / 2, LD / 2 + 0.12); g.add(veu);
      tr.andares.push({ g, fita, luz, y, veu }); }
    T.add(box(LW, 0.24, LD, 0x2A3530, 0, 4 * FH - 0.12, 0));
    // andar 1: contrato social x edital
    { const g = tr.andares[0].g; const card = (titulo, linha, x, rot) => { const c = placa(2.3, 1.6, tex(690, 480, (gg, w, h) => { gg.fillStyle = "#FFFFFF"; rr(gg, 4, 4, w - 8, h - 8, 26); gg.fill(); gg.fillStyle = "#243D32"; rr(gg, 4, 4, w - 8, 96, 26); gg.fill(); gg.fillRect(4, 60, w - 8, 40); txt(gg, titulo, w / 2, 54, 46, "#FFFFFF", 700); gg.fillStyle = "#D8E0D9"; for (let k = 0; k < 3; k++) gg.fillRect(40, 140 + k * 40, k === 2 ? 300 : 600, 16); gg.fillStyle = "#E1F4D4"; rr(gg, 30, 290, w - 60, 140, 18); gg.fill(); txt(gg, "OBJETO", 60, 326, 30, "#243D32", 700, "left"); txt(gg, linha, 60, 386, 34, "#101218", 600, "left"); })); c.position.set(x, 1.5, 0.2); c.rotation.y = rot; g.add(c); return c; };
      tr.jc = card("CONTRATO SOCIAL", "Comércio de equipamentos de informática", -1.85, 0.12); tr.je = card("EDITAL", "Fornecimento de computadores", 1.85, -0.12);
      tr.jlink = box(1.2, 0.08, 0.08, P.lim, 0, 1.25, 0.4, { emissive: P.lim, emissiveIntensity: 1.0 }); g.add(tr.jlink);
      tr.jok = placa(0.62, 0.62, tex(160, 160, (gg) => { gg.fillStyle = "#A8F27A"; gg.beginPath(); gg.arc(80, 80, 74, 0, 6.3); gg.fill(); gg.strokeStyle = "#101218"; gg.lineWidth = 16; gg.beginPath(); gg.moveTo(44, 84); gg.lineTo(70, 110); gg.lineTo(118, 52); gg.stroke(); })); tr.jok.position.set(0, 1.78, 0.45); g.add(tr.jok); }
    // andar 2: atestados e a barra dos 50%
    { const g = tr.andares[1].g; tr.at = []; for (let k = 0; k < 3; k++) { const a = grp(-2.45, 0.9 + k * 0.03, 0.6); a.add(box(1.1, 0.02, 1.4, 0xFFFFFF, 0, 0, 0)); const ap = placa(1.1, 1.4, tex(330, 420, (gg, w, h) => { gg.fillStyle = "#FFFFFF"; gg.fillRect(0, 0, w, h); gg.fillStyle = "#243D32"; gg.fillRect(0, 0, w, 70); txt(gg, "ATESTADO", w / 2, 38, 36, "#FFFFFF", 700); gg.fillStyle = "#C9D1CC"; for (let j = 0; j < 6; j++) gg.fillRect(28, 100 + j * 40, j % 3 === 2 ? 140 : 270, 14); })); ap.rotation.x = -Math.PI / 2; ap.position.y = 0.02; a.add(ap); a.rotation.y = (k - 1) * 0.12; g.add(a); tr.at.push(a); }
      g.add(box(1.4, 0.06, 1.7, P.madeira, -2.45, 0.86, 0.6)); for (const [x, z] of [[-3.05, 0.0], [-1.85, 0.0], [-3.05, 1.2], [-1.85, 1.2]]) g.add(box(0.08, 0.83, 0.08, P.madeiraEsc, x, 0.415, z));
      g.add(box(4.2, 0.42, 0.22, 0x101218, 0.9, 1.6, -0.6)); tr.bar = box(4.0, 0.3, 0.08, P.lim, 0.9, 1.6, -0.46, { emissive: P.lim, emissiveIntensity: 0.6 }); tr.bar.geometry.translate(2.0, 0, 0); tr.bar.position.x = -1.1; g.add(tr.bar);
      g.add(box(0.05, 0.9, 0.3, 0xF4F6F9, 0.9, 1.6, -0.45, { emissive: 0xF4F6F9, emissiveIntensity: 0.4 }));
      const lm = placa(2.4, 0.5, tex(480, 100, (gg, w, h) => { txt(gg, "EXIGÊNCIA ATÉ 50%", w / 2, h / 2, 44, "#F4F6F9", 700); })); lm.position.set(0.9, 2.3, -0.44); g.add(lm);
      const lq = placa(3.6, 0.42, tex(720, 84, (gg, w, h) => { txt(gg, "QUANTIDADE JÁ FORNECIDA", w / 2, h / 2, 40, "#B8C5BC", 600); })); lq.position.set(0.9, 1.05, -0.44); g.add(lq); }
    // andar 3: certidoes como baterias
    { const g = tr.andares[2].g; const C = [["CNPJ", 1.0, "ok"], ["FEDERAL", 0.8, "ok"], ["ESTADUAL", 0.62, "ok"], ["MUNICIPAL", 0.7, "ok"], ["FGTS", 0.08, "ok"], ["TRABALHISTA", 0.88, "ok"]];
      C.forEach(([n, lv, e], k) => { const t_ = tex(400, 620, () => {}); pintaCertidao(t_, n, lv, e); const p = placa(1.08, 1.67, t_); p.position.set(-2.75 + k * 1.1, 1.35, 0.3 - Math.abs(k - 2.5) * 0.12); p.rotation.y = (2.5 - k) * 0.06; g.add(p); tr.certs.push({ p, t_, n, lv, e }); }); }
    // andar 4: balanca
    { const g = tr.andares[3].g; g.add(box(1.4, 0.16, 1.0, 0x3A4048, 0, 0.08, 0.2)); g.add(cyl(0.08, 0.1, 2.0, 0xC9CDD6, 0, 1.08, 0.2, 10)); tr.viga = grp(0, 2.1, 0.2); g.add(tr.viga); tr.viga.add(box(4.6, 0.12, 0.14, 0xC9CDD6, 0, 0, 0));
      tr.pratos = []; for (const sx of [-1, 1]) { const pg = grp(sx * 2.1, 0, 0); tr.viga.add(pg); pg.add(cyl(0.015, 0.015, 0.75, 0x8A939E, 0, -0.37, 0, 6)); const pr = grp(0, -0.8, 0); pg.add(pr); pr.add(cyl(0.7, 0.6, 0.08, 0xC9CDD6, 0, 0, 0, 18));
        const bl = box(1.0, 0.7, 0.7, sx < 0 ? P.flo : 0x3E8E4F, 0, 0.39, 0); pr.add(bl); const lb = placa(0.98, 0.6, tex(300, 180, (gg, w, h) => { txt(gg, sx < 0 ? "CONTRATO" : "PATRIMÔNIO", w / 2, 60, 40, "#F4F6F9", 700); txt(gg, sx < 0 ? "R$ 480 mil" : "da empresa", w / 2, 128, sx < 0 ? 48 : 36, "#A8F27A", 700); })); lb.position.set(0, 0.39, 0.36); pr.add(lb); tr.pratos.push({ pg, pr }); }
      const mn = placa(3.6, 0.6, tex(720, 120, (gg, w, h) => { txt(gg, "MÍNIMO, SE PEDIDO: 10% = R$ 48 mil", w / 2, h / 2, 40, "#F4F6F9", 700); })); mn.position.set(0, 0.36, 1.75); g.add(mn); }
    tr.selo = placa(4.2, 1.3, tex(840, 260, (g, w, h) => { g.fillStyle = "rgba(16,18,24,0.9)"; rr(g, 6, 6, w - 12, h - 12, 50); g.fill(); g.strokeStyle = "#A8F27A"; g.lineWidth = 14; rr(g, 12, 12, w - 24, h - 24, 46); g.stroke(); txt(g, "HABILITADA", w / 2, h / 2 + 6, 120, "#A8F27A", 700); }));
    tr.selo.position.set(0, 6.6, 3.2); tr.selo.visible = false; T.add(tr.selo);
    const amb = new THREE.PointLight(0xA8F27A, 10, 30, 1.6); amb.position.set(0, 8, 8); T.add(amb); }

  // ===== #2: linha do tempo da diligencia e calendario da ME e EPP =====
  const ln = {}; { const L = R.linha; L.add(box(34, 0.3, 30, 0x16201B, 0, -0.15, 0));
    for (let x = -16; x <= 16; x += 1.5) L.add(box(0.03, 0.01, 30, P.lim, x, 0.006, 0, { transparent: true, opacity: 0.16 }));
    L.add(box(11, 0.12, 0.3, 0x59616E, 0, 0.06, 0));
    const marco = (x, a, b, cor) => { L.add(box(0.12, 1.2, 0.12, cor, x, 0.6, 0, { emissive: cor, emissiveIntensity: 0.5 })); L.add(sph(0.22, cor, x, 0.15, 0, 10, { emissive: cor, emissiveIntensity: 0.6 }));
      const p = placa(2.4, 0.8, tex(480, 160, (g, w, h) => { txt(g, a, w / 2, 56, 46, "#F4F6F9", 700); txt(g, b, w / 2, 118, 40, "#B8C5BC", 500); })); p.position.set(x, 1.65, 0.05); L.add(p); };
    marco(-2.2, "PROPOSTAS", "entregues em 10/11", 0xF4F6F9); marco(1.0, "FGTS VENCEU", "em 12/11", 0xFF6B5B);
    ln.certTex = tex(400, 620, () => {}); ln.cert = placa(1.3, 2.0, ln.certTex); ln.cert.position.set(1.0, 3.4, 0.1); L.add(ln.cert);
    ln.seta = grp(2.9, 3.4, 0.1); { const c = new THREE.Mesh(new THREE.CylinderGeometry(0.08, 0.08, 1.4, 10), basic(P.lim)); c.rotation.z = Math.PI / 2; ln.seta.add(c); const cn = new THREE.Mesh(new THREE.ConeGeometry(0.22, 0.4, 12), basic(P.lim)); cn.rotation.z = Math.PI / 2; cn.position.x = -0.85; ln.seta.add(cn); }
    ln.setaTxt = placa(2.2, 0.5, tex(440, 100, (g, w, h) => { txt(g, "DILIGÊNCIA", w / 2, h / 2, 50, "#A8F27A", 700); })); ln.setaTxt.position.set(3.05, 3.95, 0.1); L.add(ln.seta); L.add(ln.setaTxt);
    // documento novo: contorno pontilhado e X
    ln.novo = grp(4.6, 2.3, 0.1); L.add(ln.novo); { const pts = []; const w = 1.2, h = 1.6; for (const [x, y] of [[-w / 2, -h / 2], [w / 2, -h / 2], [w / 2, h / 2], [-w / 2, h / 2], [-w / 2, -h / 2]]) pts.push(new THREE.Vector3(x, y, 0)); const lg = new THREE.BufferGeometry().setFromPoints(pts); const ll = new THREE.Line(lg, new THREE.LineDashedMaterial({ color: 0xF4F6F9, dashSize: 0.12, gapSize: 0.08 })); ll.computeLineDistances(); ln.novo.add(ll);
      const nt = placa(1.6, 0.5, tex(400, 120, (g, W, H) => { txt(g, "DOCUMENTO", W / 2, 40, 40, "#B8C5BC", 700); txt(g, "NOVO", W / 2, 92, 40, "#B8C5BC", 700); })); nt.position.set(0, -1.15, 0); ln.novo.add(nt); }
    ln.x = grp(4.6, 2.3, 0.2); for (const r of [0.78, -0.78]) { const b = box(1.6, 0.22, 0.1, P.erro, 0, 0, 0, { emissive: P.erro, emissiveIntensity: 0.7 }); b.rotation.z = r; ln.x.add(b); } ln.x.visible = false; L.add(ln.x);
    // calendario (atras, em z -14)
    const cal = grp(0, 0, -14); L.add(cal); ln.dias = [];
    for (let r = 0; r < 2; r++) for (let c = 0; c < 5; c++) { const d = box(1.05, 0.12, 1.05, 0x26332D, -2.4 + c * 1.2, 0.06, -0.7 + r * 1.3); cal.add(d); const n = placa(0.8, 0.8, tex(160, 160, (g) => { txt(g, String(r * 5 + c + 1), 80, 84, 96, "#F4F6F9", 700); })); n.rotation.x = -Math.PI / 2; n.position.set(-2.4 + c * 1.2, 0.135, -0.7 + r * 1.3); cal.add(n); ln.dias.push(d); }
    ln.calRot = placa(4.8, 0.9, tex(960, 180, (g, w, h) => { txt(g, "5 dias úteis", w * 0.28, h / 2, 70, "#A8F27A", 700); txt(g, "+ 5", w * 0.78, h / 2, 70, "#F2C94C", 700); })); ln.calRot.position.set(0, 1.4, -1.8); ln.calRot.rotation.x = -0.4; cal.add(ln.calRot);
    ln.badge = placa(1.8, 0.8, tex(360, 160, (g, w, h) => { g.fillStyle = "#A8F27A"; rr(g, 4, 4, w - 8, h - 8, 70); g.fill(); txt(g, "ME / EPP", w / 2, h / 2 + 4, 66, "#101218", 700); })); ln.badge.position.set(0, 0.45, 2.7); ln.badge.rotation.x = -0.9; ln.cal = cal; cal.add(ln.badge);
    const amb = new THREE.PointLight(0xA8F27A, 10, 30, 1.6); amb.position.set(0, 7, 6); L.add(amb); const amb2 = new THREE.PointLight(0xA8F27A, 8, 20, 1.6); amb2.position.set(0, 6, -10); L.add(amb2); }

  // ---------- particulas (confete limao e branco) e moedas de lance
  const conf = new THREE.InstancedMesh(new THREE.BoxGeometry(0.22, 0.05, 0.14), new THREE.MeshStandardMaterial({ color: 0xffffff, roughness: 0.6 }), 160); scene.add(conf); conf.frustumCulled = false;
  { const cores = [new THREE.Color(P.lim), new THREE.Color(P.sup), new THREE.Color(P.flo2), new THREE.Color(P.ouro)]; for (let i = 0; i < 160; i++) conf.setColorAt(i, cores[i % 4]); }
  const dummy = new THREE.Object3D(); const hidden = new THREE.Matrix4().makeScale(0, 0, 0); const CR = []; { const rc = mulberry32(9); for (let k = 0; k < 160; k++) CR.push([rc(), rc(), rc()]); }

  // ---------- camera (mesmo formato do cena_parte3: [t, set, px,py,pz, lx,ly,lz, fov, cut, mvx,mvy,mvz, dur])
  const cam = new THREE.PerspectiveCamera(42, 1080 / 1920, 0.3, 400);
  const CAMK = (G.cam3 || [[0, "cidade", 0, 5, 30, 0, 4, 0, 45, 1]]).map(k => ({ t: k[0], set: k[1], p: new THREE.Vector3(k[2], k[3], k[4]), l: new THREE.Vector3(k[5], k[6], k[7]), fov: k[8], cut: !!k[9], mv: new THREE.Vector3(k[10] || 0, k[11] || 0, k[12] || 0), dur: k[13] || 1.6 }));
  const off = (s) => new THREE.Vector3(...SETS[s]);
  function camAt3(t) { let st = CAMK[0], pos = st.p.clone().add(off(st.set)), look = st.l.clone().add(off(st.set)), fov = st.fov, tk = st.t, mv = st.mv, setA = st.set;
    for (let i = 1; i < CAMK.length; i++) { const k = CAMK[i]; if (t < k.t) break; const p2 = k.p.clone().add(off(k.set)), l2 = k.l.clone().add(off(k.set));
      if (k.cut) { pos = p2; look = l2; fov = k.fov; } else { const s = smooth((t - k.t) / k.dur); pos.lerp(p2, s); look.lerp(l2, s); fov = lerp(fov, k.fov, s); } tk = k.t; mv = k.mv; setA = k.set; }
    const dt = t - tk; pos = pos.clone().add(mv.clone().multiplyScalar(dt)); look = look.clone().add(mv.clone().multiplyScalar(dt * 0.6));
    pos.x += Math.sin(t * 0.9) * 0.02; pos.y += Math.sin(t * 1.3 + 1) * 0.015;
    cam.position.copy(pos); cam.lookAt(look); cam.fov = fov; cam.updateProjectionMatrix();
    const o = off(setA); key.position.set(o.x + 12, o.y + 22, o.z + 16); key.target.position.copy(look); key.target.updateMatrixWorld(); return setA; }

  const pop = (t, t0, d = 0.5) => { if (t < t0) return 0; const p = clamp01((t - t0) / d) - 1; const s = 1.7; return 1 + (s + 1) * p * p * p + s * p * p; };
  const ev = (n) => (EV[n] === undefined ? 1e9 : EV[n]);


  // ---------- dispensa: limites de valor, soma no ano, aviso de 3 dias uteis, 30 cadeiras
  const dp = {}; { const D = R.dispensa; D.add(box(60, 0.3, 30, 0x16201B, 6, -0.15, 0));
    const col = (x, alt, cor, a, b) => { const g = grp(x, 0, 0); const base = box(2.2, 0.2, 2.2, 0x2A3A32, 0, 0.1, 0); g.add(base);
      const c = box(1.6, 1, 1.6, cor, 0, 0.5, 0); c.userData.alt = alt; g.add(c);
      const lb = placa(3.2, 1.3, tex(640, 260, (gg, w, h) => { txt(gg, a, w / 2, 70, 44, "#B8C5BC", 600); txt(gg, b, w / 2, 170, 84, "#F4F6F9", 700); })); g.add(lb); D.add(g); return { g, c, lb, alt }; };
    dp.c1 = col(-4.0, 1.8, P.flo2, "Compras e serviços", "R$ 65.492"); dp.c2 = col(0.2, 3.6, P.lim, "Obras e engenharia", "R$ 130.984");
    // soma no ano: caixas empilhando ate passar a linha do limite
    dp.caixas = []; for (let k = 0; k < 4; k++) { const c = grp(8.5, 0, 0); c.add(box(2.0, 0.92, 1.6, k < 3 ? 0xD9C7A3 : 0xE8B86A, 0, 0.46, 0));
      c.add(placa(1.9, 0.6, tex(380, 120, (gg, w, h) => { txt(gg, "R$ 20 mil", w / 2, h / 2, 54, "#3A2E1E", 700); }))); c.children[1].position.set(0, 0.46, 0.81); D.add(c); dp.caixas.push(c); }
    dp.linha = box(4.6, 0.06, 0.06, 0xF4F6F9, 8.5, 3.0, 0.9); D.add(dp.linha);
    dp.lt = placa(3.0, 0.53, tex(680, 120, (gg, w, h) => { txt(gg, "limite no ano: R$ 65 mil", w / 2, h / 2, 48, "#F4F6F9", 600); })); dp.lt.position.set(11.6, 2.55, 0.9); D.add(dp.lt);
    dp.x = placa(1.6, 1.6, tex(320, 320, (gg, w, h) => { gg.strokeStyle = "#FF6B5B"; gg.lineWidth = 46; gg.lineCap = "round"; gg.beginPath(); gg.moveTo(60, 60); gg.lineTo(260, 260); gg.moveTo(260, 60); gg.lineTo(60, 260); gg.stroke(); })); dp.x.position.set(11.6, 3.6, 1.0); D.add(dp.x);
    // aviso no mural + 3 dias uteis
    const mural = box(6.4, 4.6, 0.2, 0x3A4A42, 22, 3.0, -1.0); D.add(mural);
    dp.aviso = placa(5.6, 3.9, tex(1120, 780, (gg, w, h) => { gg.fillStyle = "#FFFFFF"; rr(gg, 4, 4, w - 8, h - 8, 30); gg.fill(); gg.fillStyle = "#243D32"; rr(gg, 4, 4, w - 8, 140, 30); gg.fill(); gg.fillRect(4, 100, w - 8, 44);
      txt(gg, "AVISO DE CONTRATAÇÃO DIRETA", w / 2, 78, 50, "#F4F6F9", 700); txt(gg, "Dispensa eletrônica", w / 2, 220, 44, "#59616E", 600);
      txt(gg, "30 cadeiras escolares", w / 2, 340, 78, "#101218", 700); txt(gg, "Entrega em 15 dias", w / 2, 460, 52, "#243D32", 600);
      gg.fillStyle = "#E1F4D4"; rr(gg, 160, 540, w - 320, 140, 30); gg.fill(); txt(gg, "Propostas: 3 dias úteis", w / 2, 610, 56, "#243D32", 700); })); dp.aviso.position.set(22, 3.0, -0.88); D.add(dp.aviso);
    dp.dias = []; for (let k = 0; k < 3; k++) { const g = grp(19.6 + k * 2.4, 0, 2.6); const b = box(1.9, 0.18, 1.9, 0x26332D, 0, 0.09, 0); g.add(b);
      const lb = placa(1.6, 0.8, tex(320, 160, (gg, w, h) => { txt(gg, `dia ${k + 1}`, w / 2, h / 2, 64, "#F4F6F9", 700); })); lb.rotation.x = -Math.PI / 2; lb.position.set(0, 0.2, 0); g.add(lb); D.add(g); dp.dias.push(b); }
    // 30 cadeiras
    dp.cad = []; for (let k = 0; k < 30; k++) { const r = Math.floor(k / 10), c = k % 10; const g = grp(17.5 + c * 1.0, 0, 5.2 + r * 1.1);
      g.add(box(0.62, 0.08, 0.62, 0x2F6FB0, 0, 0.5, 0)); g.add(box(0.62, 0.6, 0.08, 0x2F6FB0, 0, 0.84, -0.28));
      for (const [dx, dz] of [[-0.26, -0.26], [0.26, -0.26], [-0.26, 0.26], [0.26, 0.26]]) g.add(box(0.06, 0.48, 0.06, 0x8A929B, dx, 0.24, dz)); D.add(g); dp.cad.push(g); } }

  // ---------- ata de registro de precos: a ata, os 12 meses, o estoque de 1.000 caixas, a carona, os limites, o checklist
  const at_ = {}; { const A = R.ata; A.add(box(140, 0.3, 40, 0x16201B, 45, -0.15, 0));
    const ped = box(5.0, 0.5, 1.4, 0x2A3A32, 0, 0.25, -0.2); A.add(ped);
    at_.docT = tex(840, 1120, () => {}); at_.doc = placa(4.2, 5.6, at_.docT); at_.doc.position.set(0, 3.4, 0); A.add(at_.doc);
    at_.docFundo = box(4.4, 5.8, 0.08, 0x0E1A14, 0, 3.4, -0.06); A.add(at_.docFundo);
    at_.meses = []; const MS = ["JAN", "FEV", "MAR", "ABR", "MAI", "JUN", "JUL", "AGO", "SET", "OUT", "NOV", "DEZ"];
    for (let k = 0; k < 12; k++) { const g = grp(-4.68 + k * 0.85, 0, 3.4); const b = box(0.76, 0.16, 0.76, 0x26332D, 0, 0.08, 0); g.add(b);
      const lb = placa(0.9, 0.45, tex(220, 110, (gg, w, h) => { txt(gg, MS[k], w / 2, h / 2, 56, "#F4F6F9", 700); })); lb.scale.setScalar(0.82); lb.rotation.x = -Math.PI / 2; lb.position.set(0, 0.17, 0); g.add(lb); A.add(g); at_.meses.push(b); }
    at_.mais = placa(2.6, 1.1, tex(520, 220, (gg, w, h) => { gg.fillStyle = "#A8F27A"; rr(gg, 6, 6, w - 12, h - 12, 50); gg.fill(); txt(gg, "+1 ano", w / 2, 82, 72, "#101218", 700); txt(gg, "se for vantajoso", w / 2, 160, 40, "#243D32", 600); }));
    at_.mais.position.set(0, 0.6, 6.9); at_.mais.rotation.x = -0.5; A.add(at_.mais);
    // estoque: 40 blocos de 25 caixas (1.000), fantasma; os pedidos enchem
    at_.fant = []; at_.cx = []; const CX = 20;
    for (let k = 0; k < 40; k++) { const c = k % 8, r = Math.floor(k / 8); const x = CX + (c - 3.5) * 1.02, y = 0.32 + r * 0.64;
      const f = box(0.94, 0.58, 0.94, P.lim, x, y, 0); f.material = new THREE.MeshBasicMaterial({ color: P.lim, transparent: true, opacity: 0.1, depthWrite: false }); A.add(f); at_.fant.push(f);
      const e = new THREE.LineSegments(new THREE.EdgesGeometry(new THREE.BoxGeometry(0.94, 0.58, 0.94)), new THREE.LineBasicMaterial({ color: P.lim, transparent: true, opacity: 0.45 })); e.position.set(x, y, 0); A.add(e); f.userData.e = e;
      const cb = box(0.92, 0.56, 0.92, 0xD9C7A3, x, y, 0); cb.visible = false; A.add(cb); at_.cx.push(cb); }
    const pl = (s1, s2, cor, w = 4.2) => placa(w, w * 0.25, tex(840, 210, (gg, W_, H_) => { gg.fillStyle = cor; rr(gg, 6, 6, W_ - 12, H_ - 12, 50); gg.fill(); let fz = 70; gg.font = `700 ${fz}px ${FONT}`; while (gg.measureText(s1).width > W_ - 70 && fz > 30) { fz -= 2; gg.font = `700 ${fz}px ${FONT}`; } txt(gg, s1, W_ / 2, s2 ? 78 : H_ / 2, fz, cor === "#A8F27A" ? "#101218" : "#F4F6F9", 700); if (s2) txt(gg, s2, W_ / 2, 160, 44, cor === "#A8F27A" ? "#243D32" : "#B8C5BC", 600); }));
    at_.tTopo = pl("1.000 caixas", "registradas na ata", "#243D32"); at_.tTopo.position.set(CX, 3.75, 0.3); A.add(at_.tTopo);
    at_.pMar = pl("Março: 100", "", "#A8F27A", 3.0); at_.pMar.position.set(CX - 2.0, 1.3, 0.9); A.add(at_.pMar);
    at_.pJun = pl("Junho: 50", "", "#A8F27A", 3.0); at_.pJun.position.set(CX + 1.6, 1.3, 0.9); A.add(at_.pJun);
    at_.pFor = pl("Compromisso de fornecer", "", "#A8F27A", 5.2); at_.pFor.position.set(CX, 6.0, 0.3); A.add(at_.pFor);
    at_.pObr = pl("Compra obrigatória", "", "#59616E", 5.2); at_.pObr.position.set(CX, 4.8, 0.3); A.add(at_.pObr);
    at_.xObr = placa(1.1, 1.1, tex(320, 320, (gg) => { gg.strokeStyle = "#FF6B5B"; gg.lineWidth = 46; gg.lineCap = "round"; gg.beginPath(); gg.moveTo(60, 60); gg.lineTo(260, 260); gg.moveTo(260, 60); gg.lineTo(60, 260); gg.stroke(); })); at_.xObr.position.set(CX + 3.2, 4.8, 0.4); A.add(at_.xObr);
    at_.p300 = pl("300 de 1.000", "pedidas", "#F4F6F9"); at_.p300.material.map = tex(840, 210, (gg, W_, H_) => { gg.fillStyle = "#F4F6F9"; rr(gg, 6, 6, W_ - 12, H_ - 12, 50); gg.fill(); txt(gg, "300 de 1.000", W_ / 2, 78, 70, "#101218", 700); txt(gg, "pedidas", W_ / 2, 160, 44, "#59616E", 600); }); at_.p300.position.set(CX, 1.4, 0.9); A.add(at_.p300);
    // carona: o fornecedor, o gerenciador com a ata, tres orgaos
    const CR_ = 44; const predio = (x, z, cor, rot, nome) => { const g = grp(x, 0, z); g.add(box(2.6, 2.4, 2.0, cor, 0, 1.2, 0)); g.add(box(2.9, 0.25, 2.3, 0x2A3A32, 0, 2.52, 0));
        for (let i = 0; i < 2; i++) for (let j = 0; j < 2; j++) g.add(box(0.5, 0.45, 0.03, 0x9FC6DA, -0.6 + j * 1.2, 0.8 + i * 0.9, 1.02));
        const lb = placa(3.2, 0.8, tex(640, 160, (gg, w, h) => { txt(gg, nome, w / 2, h / 2, 64, "#F4F6F9", 700); })); lb.position.set(0, 3.25, 0.2); g.add(lb); g.rotation.y = rot; A.add(g); return g; };
    at_.forn = predio(CR_ - 5.0, 0.6, 0xD9C7A3, 0.3, "Fornecedor"); at_.ger = predio(CR_, -3.2, P.creme, 0, "Gerenciador");
    at_.orgs = [predio(CR_ + 4.6, -1.4, 0xCFE1D6, -0.3, "Órgão B"), predio(CR_ + 5.2, 2.6, 0xE9E2F2, -0.5, "Órgão C"), predio(CR_ + 1.6, 5.4, 0xF1E6C8, -0.2, "Órgão D")];
    at_.mini = placa(1.5, 2.0, tex(300, 400, (gg, w, h) => { gg.fillStyle = "#FFFFFF"; rr(gg, 4, 4, w - 8, h - 8, 20); gg.fill(); gg.fillStyle = "#243D32"; rr(gg, 4, 4, w - 8, 80, 20); gg.fill(); gg.fillRect(4, 50, w - 8, 34); txt(gg, "ATA", w / 2, 50, 50, "#FFFFFF", 700); gg.fillStyle = "#C9D1CC"; for (let k = 0; k < 6; k++) gg.fillRect(30, 130 + k * 40, k % 3 === 2 ? 120 : 240, 14); }));
    at_.mini.position.set(CR_, 1.6, 0.6); A.add(at_.mini);
    at_.lig = at_.orgs.map(o => { const dx = o.position.x - CR_, dz = o.position.z - 0.6; const L_ = Math.hypot(dx, dz); const b = box(1, 0.08, 0.08, P.lim, 0, 0.2, 0); b.material = mat(P.lim, { emissive: P.lim, emissiveIntensity: 0.6 }); b.userData = { L: L_, a: Math.atan2(-dz, dx), x0: CR_, z0: 0.6 }; A.add(b); return b; });
    const ok = (cor) => placa(1.1, 1.1, tex(320, 320, (gg) => { gg.fillStyle = cor; gg.beginPath(); gg.arc(160, 160, 150, 0, 6.3); gg.fill(); gg.strokeStyle = "#101218"; gg.lineWidth = 40; gg.lineCap = "round"; gg.lineJoin = "round"; gg.beginPath(); gg.moveTo(85, 165); gg.lineTo(140, 220); gg.lineTo(240, 105); gg.stroke(); }));
    at_.okG = ok("#A8F27A"); at_.okG.position.set(CR_, 4.4, -3.0); A.add(at_.okG); at_.okF = ok("#A8F27A"); at_.okF.position.set(CR_ - 5.0, 4.4, 0.8); A.add(at_.okF);
    at_.just = pl("Preço vantajoso?", "o órgão precisa mostrar", "#F4F6F9", 4.2); at_.just.material.map = tex(840, 210, (gg, W_, H_) => { gg.fillStyle = "#F4F6F9"; rr(gg, 6, 6, W_ - 12, H_ - 12, 50); gg.fill(); txt(gg, "Preço vantajoso?", W_ / 2, 78, 66, "#101218", 700); txt(gg, "o órgão precisa mostrar", W_ / 2, 160, 42, "#59616E", 600); }); at_.just.position.set(CR_ + 4.6, 6.2, -1.0); at_.just.rotation.y = -0.35; A.add(at_.just);
    at_.ent = []; for (let k = 0; k < 9; k++) { const b = box(0.55, 0.4, 0.55, 0xD9C7A3, 0, 0, 0); b.visible = false; A.add(b); at_.ent.push(b); }
    // limites: registrado, cada carona, todas as caronas
    const LX = 66; const coluna = (x, alt, cor, a, b) => { const g = grp(x, 0, 0); g.add(box(2.4, 0.2, 2.4, 0x2A3A32, 0, 0.1, 0)); const c = box(1.8, 1, 1.8, cor, 0, 0.5, 0); g.add(c);
        const lb = placa(3.4, 1.3, tex(680, 260, (gg, w, h) => { txt(gg, a, w / 2, 70, 44, "#B8C5BC", 600); txt(gg, b, w / 2, 170, 80, "#F4F6F9", 700); })); g.add(lb); A.add(g); return { g, c, lb, alt }; };
    at_.c0 = coluna(LX - 4.2, 2.0, P.flo2, "registrado na ata", "1.000"); at_.c1 = coluna(LX, 1.0, P.lim, "cada carona, no máx.", "500"); at_.c2 = coluna(LX + 4.2, 4.0, P.lim, "todas as caronas", "2.000");
    // checklist do edital
    const KX = 88; at_.quadro = box(7.6, 6.0, 0.2, 0x3A4A42, KX, 3.4, -1.0); A.add(at_.quadro);
    at_.tq = placa(7.0, 1.1, tex(1400, 220, (gg, w, h) => { txt(gg, "No edital, antes do lance", w / 2, h / 2, 84, "#F4F6F9", 700); })); at_.tq.position.set(KX, 5.75, -0.88); A.add(at_.tq);
    at_.fic = ["Quantidade máxima", "Prazo de cada pedido", "Locais de entrega"].map((n, k) => { const t_ = tex(1300, 240, () => {}); const p_ = placa(6.6, 1.22, t_); p_.position.set(KX, 4.3 - k * 1.5, -0.87); A.add(p_); return { t_, p_, n }; }); }
  function pintaAta(e) { retex(at_.docT, (g, w, h) => { g.fillStyle = "#FFFFFF"; rr(g, 4, 4, w - 8, h - 8, 30); g.fill(); g.fillStyle = "#243D32"; rr(g, 4, 4, w - 8, 190, 30); g.fill(); g.fillRect(4, 140, w - 8, 54);
      txt(g, "ATA DE REGISTRO", w / 2, 76, 62, "#FFFFFF", 700); txt(g, "DE PREÇOS", w / 2, 150, 62, "#FFFFFF", 700);
      const lin_ = (y, a, b, on) => { if (on) { g.fillStyle = "#E1F4D4"; rr(g, 40, y - 52, w - 80, 104, 20); g.fill(); } txt(g, a, 70, y - 18, 36, "#59616E", 500, "left"); txt(g, b, 70, y + 26, 50, "#101218", 700, "left"); };
      lin_(290, "Item", "Papel A4, caixa", false); lin_(430, "Preço registrado", "R$ 210,00 a caixa", e.p); lin_(570, "Quantidade máxima", "até 1.000 caixas", e.q); lin_(710, "Fornecedor", "Sua Empresa Ltda", e.f);
      txt(g, "exemplo ilustrativo", w / 2, 800, 30, "#8A929B", 500);
      g.strokeStyle = "#101218"; g.lineWidth = 3; g.beginPath(); g.moveTo(160, 1000); g.lineTo(w - 160, 1000); g.stroke(); txt(g, "assinatura do fornecedor", w / 2, 1040, 30, "#59616E", 500);
      if (e.s > 0) { g.strokeStyle = "#1C3A8A"; g.lineWidth = 7; g.lineCap = "round"; g.beginPath(); const n = Math.floor(60 * e.s); for (let i = 0; i <= n; i++) { const x = 200 + i * 7.5, y = 960 + Math.sin(i * 0.55) * 26 * Math.sin(i * 0.11 + 1); if (i === 0) g.moveTo(x, y); else g.lineTo(x, y); } g.stroke(); } }); }
  function pintaFic(f, on) { retex(f.t_, (g, w, h) => { g.fillStyle = on ? "#A8F27A" : "#26332D"; rr(g, 8, 8, w - 16, h - 16, 60); g.fill(); g.fillStyle = on ? "#101218" : "#59616E"; g.beginPath(); g.arc(120, h / 2, 60, 0, 6.3); g.fill();
      if (on) { g.strokeStyle = "#A8F27A"; g.lineWidth = 18; g.lineCap = "round"; g.beginPath(); g.moveTo(90, h / 2); g.lineTo(115, h / 2 + 25); g.lineTo(152, h / 2 - 22); g.stroke(); } txt(g, f.n, 220, h / 2, 84, on ? "#101218" : "#B8C5BC", 700, "left"); }); }
  // ---------- #7 plano de contratacoes anual: lista real, corrida, setores, maio, portal, plano x edital, checklist
  const pn = {}; { const A = R.plano; A.add(box(300, 0.3, 60, 0x16201B, 100, -0.15, 0));
    const pl = (s1, s2, cor, w = 4.2) => placa(w, w * 0.25, tex(840, 210, (gg, W_, H_) => { const cl = cor === "#A8F27A" || cor === "#F4F6F9" || cor === "#F2C94C"; gg.fillStyle = cor; rr(gg, 6, 6, W_ - 12, H_ - 12, 50); gg.fill(); let fz = 74; gg.font = `700 ${fz}px ${FONT}`; while (gg.measureText(s1).width > W_ - 70 && fz > 30) { fz -= 2; gg.font = `700 ${fz}px ${FONT}`; } txt(gg, s1, W_ / 2, s2 ? 78 : H_ / 2, fz, cl ? "#101218" : "#F4F6F9", 700); if (s2) txt(gg, s2, W_ / 2, 160, 46, cl ? "#243D32" : "#B8C5BC", 600); }));
    const put = (o, x, y, z) => { o.position.set(x, y, z); A.add(o); return o; };
    // (0) a lista e o edital
    A.add(box(5.6, 0.5, 1.4, 0x2A3A32, 0, 0.25, -0.2));
    pn.lt = tex(960, 1240, () => {}); pn.lista = put(placa(4.8, 6.2, pn.lt), 0, 3.75, 0); pn.listaF = put(box(5.0, 6.4, 0.08, 0x0E1A14, 0, 3.75, -0.08), 0, 3.75, -0.08);
    A.add(box(5.6, 0.5, 1.4, 0x2A3A32, 6.4, 0.25, -0.2));
    pn.ed = put(placa(4.8, 6.2, tex(960, 1240, (g, w, h) => { g.fillStyle = "#FFFFFF"; rr(g, 4, 4, w - 8, h - 8, 34); g.fill(); g.fillStyle = "#A8F27A"; rr(g, 4, 4, w - 8, 220, 34); g.fill(); g.fillRect(4, 160, w - 8, 64);
      txt(g, "PREGÃO ELETRÔNICO", w / 2, 82, 66, "#101218", 700); txt(g, "aberto em dezembro", w / 2, 164, 46, "#243D32", 600);
      const L_ = (y, a, b, f = 62) => { txt(g, a, 70, y, 40, "#59616E", 500, "left"); txt(g, b, 70, y + 70, f, "#101218", 700, "left"); };
      L_(330, "Quem compra", "Educação, Porto Belo/SC"); L_(520, "O que", "Uniformes escolares"); L_(900, "Propostas", "até 06/01/2027");
      g.fillStyle = "#E1F4D4"; rr(g, 40, 660, w - 80, 170, 26); g.fill(); txt(g, "R$ 4.271.211", 70, 745, 104, "#243D32", 700, "left"); txt(g, "Fonte: PNCP", w / 2, 1160, 38, "#8A929B", 500); })), 6.4, 3.75, 0);
    pn.edF = put(box(5.0, 6.4, 0.08, 0x0E1A14, 0, 0, 0), 6.4, 3.75, -0.08);
    // (1) a corrida: MAI perto, DEZ longe; duas raias
    const X1 = 30, MS = ["MAI", "JUN", "JUL", "AGO", "SET", "OUT", "NOV", "DEZ"]; pn.tiles = [];
    for (let k = 0; k < 8; k++) for (const r of [0, 1]) { const x = X1 + (r ? 1.5 : -1.5), z = 4 - k * 2.0; const b = put(box(2.6, 0.14, 1.8, 0x26332D, 0, 0, 0), x, 0.08, z);
      const lb = put(placa(1.5, 0.75, tex(300, 150, (g, w, h) => txt(g, MS[k], w / 2, h / 2, 100, "#F4F6F9", 700))), x + (r ? 0.45 : -0.45), 0.17, z + 0.3); lb.rotation.x = -Math.PI / 2; pn.tiles.push({ b, k, r, lb }); }
    const gz = 4 - 7 * 2.0 - 1.6; pn.gate = grp(X1, 0, gz); A.add(pn.gate); for (const dx of [-3.2, 3.2]) pn.gate.add(box(0.5, 5.4, 0.5, P.flo2, dx, 2.7, 0));
    pn.gate.add(box(6.9, 1.5, 0.6, P.flo2, 0, 5.6, 0)); { const n = placa(6.2, 1.24, tex(1240, 248, (g, w, h) => txt(g, "EDITAL", w / 2, h / 2, 190, "#F4F6F9", 700))); n.position.set(0, 5.6, 0.32); pn.gate.add(n); }
    pn.luz = box(5.9, 4.8, 0.04, P.lim, 0, 2.42, -0.1, { emissive: P.lim, emissiveIntensity: 0.9 }); pn.luz.material = new THREE.MeshBasicMaterial({ color: P.lim, transparent: true, opacity: 0 }); pn.luz.castShadow = false; pn.gate.add(pn.luz);
    pn.ra = gente({ camisa: P.lim, calca: P.gra2, pele: P.pele[1], cabelo: P.cabelo[0] }); A.add(pn.ra); pn.rb = gente({ camisa: 0xF4D6C4, calca: 0x34405A, pele: P.pele[0], cabelo: P.cabelo[1] }); A.add(pn.rb);
    pn.ta = put(pl("Leu o plano", "", "#A8F27A", 2.7), X1 - 1.5, 3, 4); pn.tb = put(pl("Esperou o edital", "", "#F4F6F9", 2.7), X1 + 1.5, 3, 4);
    pn.m7 = put(pl("Quase 7 meses", "", "#A8F27A", 4.4), X1, 8.0, gz + 0.3); pn.d26 = put(pl("26 dias", "", "#F4F6F9", 4.4), X1, 9.4, gz + 0.3);
    pn.ck = ["Certidões", "Estoque", "Caixa"].map((s, k) => put(pl("✓ " + s, "", "#243D32", 1.9), X1 - 3.0, 1, 0));
    // (2) os setores e a area de compras
    const X2 = 60; const predio = (x, z, cor, rot, nome, w = 2.8) => { const g = grp(x, 0, z); g.add(box(w, 2.6, 2.2, cor, 0, 1.3, 0)); g.add(box(w + 0.3, 0.28, 2.5, 0x2A3A32, 0, 2.74, 0)); for (let j = 0; j < 2; j++) g.add(box(0.6, 0.55, 0.04, 0x9FC6DA, -0.75 + j * 1.5, 1.7, 1.115)); g.add(box(0.7, 1.2, 0.04, 0x5A3E2A, 0, 0.6, 1.115));
      const lb = placa(3.6, 0.9, tex(720, 180, (gg, W_, H_) => txt(gg, nome, W_ / 2, H_ / 2, 92, "#F4F6F9", 700))); lb.position.set(0, 3.5, 0.3); g.add(lb); g.rotation.y = rot; A.add(g); return g; };
    pn.set = [predio(X2 - 3.9, -2.2, 0xF1E6C8, 0.25, "Escola"), predio(X2, -4.4, 0xCFE1D6, 0, "Saúde"), predio(X2 + 3.9, -2.2, 0xD5E4F1, -0.25, "Garagem")];
    { const m = mesa(3.0, 1.4); m.position.set(X2, 0, 3.4); m.rotation.y = Math.PI; A.add(m); pn.comp = figurante(2); pn.comp.position.set(X2 + 1.05, 0, 2.15); A.add(pn.comp); }
    const papel = (nome, cor) => { const g = grp(); g.add(box(0.9, 0.03, 1.15, 0xFFFFFF, 0, 0, 0)); const f = placa(0.86, 1.1, tex(258, 330, (gg, w, h) => { gg.fillStyle = cor; gg.fillRect(0, 0, w, 74); txt(gg, nome, w / 2, 40, 40, "#101218", 700); gg.fillStyle = "#C9D1CC"; for (let k = 0; k < 6; k++) gg.fillRect(24, 110 + k * 34, k % 3 === 2 ? 110 : 205, 14); })); f.rotation.x = -Math.PI / 2; f.position.y = 0.028; g.add(f); A.add(g); return g; };
    pn.pap = [papel("Escola", "#F2C94C"), papel("Saúde", "#7FD3C4"), papel("Garagem", "#9FC6DA")];
    pn.pq = put(placa(3.0, 3.9, tex(600, 780, (g, w, h) => { g.fillStyle = "#FFFFFF"; rr(g, 4, 4, w - 8, h - 8, 26); g.fill(); g.fillStyle = "#243D32"; rr(g, 4, 4, w - 8, 210, 26); g.fill(); g.fillRect(4, 150, w - 8, 64); txt(g, "PLANO DE", w / 2, 62, 58, "#FFFFFF", 700); txt(g, "CONTRATAÇÕES ANUAL", w / 2, 142, 42, "#A8F27A", 700);
      ["#F2C94C", "#7FD3C4", "#9FC6DA"].forEach((c, k) => { g.fillStyle = c; rr(g, 40, 260 + k * 165, 60, 120, 14); g.fill(); g.fillStyle = "#C9D1CC"; for (let j = 0; j < 3; j++) g.fillRect(130, 275 + k * 165 + j * 38, j === 2 ? 230 : 420, 18); }); })), X2 - 0.2, 3.1, 4.3);
    // (3) maio
    const X3 = 90; A.add(box(8.0, 8.2, 0.3, 0x24332C, X3, 4.6, -0.6)); put(placa(7.4, 1.4, tex(1480, 280, (g, w, h) => { txt(g, "MAIO", w / 2, 105, 150, "#F4F6F9", 700); txt(g, "do ano anterior", w / 2, 230, 74, "#B8C5BC", 600); })), X3, 7.75, -0.43);
    pn.dias = []; for (let d = 1; d <= 31; d++) { const c = (d - 1) % 7, r = Math.floor((d - 1) / 7); const x = X3 - 3.0 + c * 1.0, y = 6.2 - r * 1.05; const b = put(box(0.88, 0.92, 0.14, 0x3A4A42, 0, 0, 0), x, y, -0.36); put(placa(0.8, 0.8, tex(160, 160, (g, w, h) => txt(g, String(d), w / 2, h / 2, 82, "#F4F6F9", 700))), x, y, -0.27); pn.dias.push(b); }
    pn.car = put(placa(5.6, 1.7, tex(1120, 340, (g, w, h) => { g.strokeStyle = "#A8F27A"; g.lineWidth = 18; g.fillStyle = "rgba(16,18,24,0.94)"; rr(g, 14, 14, w - 28, h - 28, 40); g.fill(); g.stroke(); txt(g, "APROVADO", w / 2, h / 2, 170, "#A8F27A", 700); })), X3, 3.6, 0.2); pn.car.rotation.z = 0.09;
    pn.reg = put(pl("Estados e municípios", "cada um com a sua regra", "#F4F6F9", 6.6), X3, 1.5, 0.6);
    // (4) o portal
    const X4 = 120; A.add(box(7.4, 8.6, 0.3, P.gra, X4, 5.0, -0.3)); A.add(box(1.2, 0.8, 0.6, P.gra2, X4, 0.4, -0.3)); pn.pt = tex(1400, 1640, () => {}); put(placa(7.0, 8.2, pn.pt), X4, 5.0, -0.13);
    // (5) plano x edital
    const X5 = 150; const folha = (tit, sub, cor, ct, x) => put(placa(3.6, 4.7, tex(720, 940, (g, w, h) => { g.fillStyle = "#FFFFFF"; rr(g, 4, 4, w - 8, h - 8, 30); g.fill(); g.fillStyle = cor; rr(g, 4, 4, w - 8, 190, 30); g.fill(); g.fillRect(4, 140, w - 8, 54); txt(g, tit, w / 2, 100, 110, ct, 700); g.fillStyle = "#D5DBD7"; for (let k = 0; k < 7; k++) g.fillRect(60, 260 + k * 62, k % 3 === 2 ? 330 : 600, 22); txt(g, sub, w / 2, 820, 74, "#101218", 700); })), x, 3.6, 0);
    pn.fP = folha("PLANO", "intenção", "#F2C94C", "#101218", X5 - 2.15); pn.fE = folha("EDITAL", "compra aberta", "#A8F27A", "#101218", X5 + 2.15);
    pn.dif = put(placa(1.5, 1.5, tex(300, 300, (g) => { g.fillStyle = "#101218"; g.beginPath(); g.arc(150, 150, 146, 0, 6.3); g.fill(); g.strokeStyle = "#F4F6F9"; g.lineWidth = 26; g.lineCap = "round"; g.beginPath(); g.moveTo(80, 118); g.lineTo(220, 118); g.moveTo(80, 182); g.lineTo(220, 182); g.moveTo(195, 70); g.lineTo(105, 230); g.stroke(); })), X5, 3.9, 0.4);
    pn.risco = [["Muda de valor", 4.55], ["Atrasa", 3.65], ["Não sai do papel", 2.75]].map(([s, y]) => put(pl(s, "", "#F2C94C", 3.1), X5 - 2.15, y, 0.12)); pn.risco.forEach(o => { }); 
    // (6) municipios com e sem plano
    const X6 = 175; pn.mun = []; for (let k = 0; k < 12; k++) { const c = k % 3, r = Math.floor(k / 3); const g = grp(X6 - 2.7 + c * 2.7, 0, 3 - r * 3.0); const on = ![1, 5, 6, 10, 11].includes(k); const cor = on ? P.creme : 0x3A4440; g.add(box(1.8, 1.3, 1.3, cor, 0, 0.65, 0)); g.add(box(2.0, 0.2, 1.5, on ? P.sup : 0x2A332F, 0, 1.4, 0)); for (let i = 0; i < 3; i++) g.add(box(0.16, 1.1, 0.16, on ? P.sup : 0x2A332F, -0.6 + i * 0.6, 0.6, 0.75));
      const d = placa(0.8, 1.04, tex(160, 208, (gg, w, h) => { gg.fillStyle = "#A8F27A"; rr(gg, 3, 3, w - 6, h - 6, 16); gg.fill(); gg.fillStyle = "#243D32"; for (let j = 0; j < 5; j++) gg.fillRect(26, 40 + j * 30, j === 4 ? 60 : 108, 12); })); d.position.set(0, 2.2, 0.2); g.add(d); A.add(g); pn.mun.push({ g, d, on }); }
    // (7) checklist
    const X7 = 205; A.add(box(7.6, 6.4, 0.2, 0x3A4A42, X7, 3.6, -1.0)); put(placa(7.0, 1.1, tex(1400, 220, (gg, w, h) => txt(gg, "Com a lista na mão", w / 2, h / 2, 96, "#F4F6F9", 700))), X7, 6.05, -0.88);
    pn.fic = ["Quem compra", "Certidões em dia", "Estoque e caixa"].map((n, k) => { const t_ = tex(1300, 240, () => {}); const p_ = put(placa(6.6, 1.22, t_), X7, 4.5 - k * 1.5, -0.87); return { t_, p_, n }; }); }
  const ITENS = [["Uniforme, mochila e kit", 5000000], ["Combustível", 1300000], ["Livros didáticos", 1000000], ["Mobiliário", 1000000], ["Educativo e esportivo", 800000], ["Reforma", 800000], ["Veículos", 580000]];
  const brlp = (v) => "R$ " + Math.round(v).toLocaleString("pt-BR");
  function pintaLista(e) { retex(pn.lt, (g, w, h) => { g.fillStyle = "#FFFFFF"; rr(g, 4, 4, w - 8, h - 8, 34); g.fill(); g.fillStyle = "#243D32"; rr(g, 4, 4, w - 8, 220, 34); g.fill(); g.fillRect(4, 160, w - 8, 64);
      if (!e.real) { txt(g, "O QUE VAMOS", w / 2, 78, 70, "#FFFFFF", 700); txt(g, "COMPRAR EM 2027", w / 2, 160, 70, "#A8F27A", 700); for (let k = 0; k < e.n; k++) { const y = 300 + k * 118; g.fillStyle = "#E1F4D4"; rr(g, 60, y - 34, 68, 68, 16); g.fill(); g.strokeStyle = "#3E8E4F"; g.lineWidth = 10; g.beginPath(); g.moveTo(76, y); g.lineTo(90, y + 15); g.lineTo(113, y - 14); g.stroke(); g.fillStyle = "#C9D1CC"; rr(g, 160, y - 16, [520, 430, 560, 380, 500, 450, 540, 400][k], 32, 12); g.fill(); g.fillStyle = "#DDE3DF"; rr(g, 760, y - 16, 130, 32, 12); g.fill(); } return; }
      txt(g, "PLANO DE CONTRATAÇÕES", w / 2, 76, 58, "#FFFFFF", 700); txt(g, "2027 · Educação, Porto Belo/SC", w / 2, 160, 46, "#A8F27A", 600);
      ITENS.forEach(([a, v], k) => { const y = 296 + k * 92; const on = e.hl && k === 0; if (on) { g.fillStyle = "#A8F27A"; rr(g, 34, y - 43, w - 68, 86, 20); g.fill(); } g.globalAlpha = e.hl && !on ? 0.35 : 1; txt(g, a, 60, y, 42, "#101218", on ? 700 : 600, "left"); txt(g, brlp(v), w - 60, y, 42, "#243D32", 700, "right"); g.globalAlpha = 1; });
      txt(g, "e mais " + (111 - 7) + " itens", w / 2, 946, 36, "#8A929B", 500); g.fillStyle = "#EEF2EF"; rr(g, 34, 986, w - 68, 150, 24); g.fill(); if (e.q > 0) txt(g, Math.round(e.q * 111) + " itens", 70, 1062, 60, "#101218", 700, "left"); if (e.v > 0) txt(g, brlp(e.v * 42803600), w - 70, 1062, 60, "#243D32", 700, "right");
      txt(g, "Publicado no PNCP em 22/05/2026", w / 2, 1186, 36, "#8A929B", 500); }); }
  function pintaPortal(m, c) { retex(pn.pt, (g, w, h) => { g.fillStyle = "#F4F6F9"; g.fillRect(0, 0, w, h); g.fillStyle = "#243D32"; g.fillRect(0, 0, w, 210); txt(g, "PNCP", 70, 84, 96, "#FFFFFF", 700, "left"); txt(g, "Portal Nacional de Contratações Públicas", 70, 164, 46, "#B8C5BC", 500, "left");
      if (m < 2) { ["Editais", "Atas", "Contratos", "Planos de contratação"].forEach((s, k) => { const on = k === 3 && m === 1; g.fillStyle = on ? "#A8F27A" : "#FFFFFF"; rr(g, 70, 290 + k * 310, w - 140, 250, 40); g.fill(); g.strokeStyle = on ? "#243D32" : "#DDE3DF"; g.lineWidth = on ? 10 : 5; g.stroke(); txt(g, s, 140, 415 + k * 310, 92, "#101218", on ? 700 : 600, "left"); txt(g, "›", w - 150, 405 + k * 310, 130, on ? "#101218" : "#A9B2AC", 600); }); }
      else { txt(g, "Item 52 do plano de 2027", 70, 290, 58, "#59616E", 600, "left"); [["O que pretendem comprar", "Uniforme, mochila e kit"], ["Quanto pretendem gastar", "R$ 5.000.000"], ["Data desejada", "26/01/2027"]].forEach(([a, b], k) => { const on = c > k; g.fillStyle = on ? "#A8F27A" : "#FFFFFF"; rr(g, 70, 370 + k * 390, w - 140, 340, 44); g.fill(); g.strokeStyle = "#DDE3DF"; g.lineWidth = on ? 0.01 : 5; g.stroke(); txt(g, a, 140, 470 + k * 390, 62, on ? "#243D32" : "#8A929B", 600, "left"); if (on) txt(g, b, 140, 595 + k * 390, 86, "#101218", 700, "left"); else { g.fillStyle = "#E3E8E5"; rr(g, 140, 565 + k * 390, 700, 56, 20); g.fill(); } }); } }); }

  function renderAt(t) {
    const setA = camAt3(t); for (const n in R) R[n].visible = n === setA; scene.background = BG[BGSET[setA]];
    const arenaLike = BGSET[setA] === "arena";
    key.intensity = arenaLike ? 1.3 : 2.5; hemi.intensity = arenaLike ? 0.55 : 1.25; rim.intensity = arenaLike ? 1.2 : 0.6; renderer.toneMappingExposure = arenaLike ? 1.15 : 1.05;

    // --- cidade: bandeira, pedestres, caixas
    { const A = R.cidade; const b = A.userData.band, pa = b.geometry.attributes.position, base = b.userData.base; for (let i = 0; i < pa.count; i++) { const x = base[i * 3]; pa.array[i * 3 + 2] = Math.sin(x * 2.4 - t * 5) * 0.12 * (x + 1.2); } pa.needsUpdate = true; b.geometry.computeVertexNormals();
      A.userData.pedestres.forEach((p, i) => { p.visible = t < 30; const u = ((t * 0.04 + i * 0.21) % 1); const dir = i % 2 ? 1 : -1; p.position.set(-24 + u * 48 * (dir > 0 ? 1 : -1) + (dir < 0 ? 48 : 0), 0, 10.2 + (i % 3) * 0.5); p.rotation.y = dir > 0 ? Math.PI / 2 : -Math.PI / 2; anima(p, t + i, "andando"); });
      A.userData.caixas.forEach((c, i) => { const k = pop(t, ev("caixas") + i * 0.07, 0.4); c.scale.setScalar(Math.max(0.001, k)); c.visible = k > 0.01; });
      const h0 = ev("homolog"); hm.doc.visible = t >= h0 - 0.6; hm.doc.position.y = 0.2 + (1 - smooth(lin(t, h0 - 0.6, h0 - 0.1))) * 3;
      hm.car.visible = t >= h0 - 0.5 && t < h0 + 2.2; { const d = t - h0; const y = d < 0 ? lerp(8, 0.1, smooth(lin(t, h0 - 0.5, h0))) : (d < 0.25 ? 0.1 : lerp(0.1, 8, smooth(lin(t, h0 + 0.6, h0 + 1.6)))); hm.car.position.set(0, y + 0.2, 6.2); }
      hm.tinta.visible = t >= h0; }

    // --- predio: telas com numero, interrogacoes, figurantes
    salas.forEach((s, i) => { const tn = ev("numeros") + i * 0.18; if (s.tt.userData.n !== (t >= tn)) { s.tt.userData.n = (t >= tn); if (t >= tn) telaNumero(s, i + 1, i === 6 ? "#A8F27A" : "#F4F6F9"); else retex(s.tt, (g, w, h) => { g.fillStyle = "#0E1A14"; g.fillRect(0, 0, w, h); txt(g, "edital", w / 2, h / 2, 60, "#59616E", 500); }); }
      const qk = pop(t, ev("interroga") + i * 0.12, 0.4); s.q.visible = qk > 0.01 && t < ev("interroga") + 6; s.q.scale.setScalar(Math.max(0.001, qk)); s.q.position.y = 2.55 + Math.sin(t * 2 + i) * 0.06;
      anima(s.p, t + i, "digitando"); exprAt(s.p, i === 6 ? [[0, "foco"]] : [[0, "neutro"]], t); });

    // --- escritorio
    { exprAt(prot, G.expr, t); anima(prot, t, kf(G.prot_modo, t, 0, 0.01) > 0.5 ? "fala" : "digitando");
      const ab = smooth(lin(t, ev("edital_abre"), ev("edital_abre") + 1.0)); const fecha = smooth(lin(t, ev("edital_fecha"), ev("edital_fecha") + 0.8));
      docs.forEach((d, i) => { const k = smooth(lin(ab * (1 - fecha), i * 0.12, i * 0.12 + 0.64)); const col = i % 2, row = Math.floor(i / 2);
        d.position.set(lerp(-0.9, -2.0 + col * 1.2, k), lerp(0.82 + i * 0.035, 3.05 - row * 0.95, k), lerp(-1.05, -1.6, k)); d.rotation.x = lerp(0, Math.PI / 2, k); d.rotation.y = lerp(0, (col ? -1 : 1) * 0.12, k); d.scale.setScalar(lerp(1, 0.72, k)); });
      const dias = kf(G.cal, t, 0, 0.9); desenhaCal(dias);
      if (telaEsc.userData.m !== (t >= ev("tela_proposta"))) { telaEsc.userData.m = (t >= ev("tela_proposta")); desenhaTelaEsc(t >= ev("tela_proposta") ? "proposta" : "edital"); }
      const e0 = ev("envelope"); envelope.visible = t >= e0 && t < e0 + 2.4; if (envelope.visible) { const u = smooth(lin(t, e0, e0 + 2.2)); envelope.position.set(lerp(0.9, 3.6, u), 0.86 + Math.sin(u * Math.PI) * 2.2 + u * 1.6, lerp(-0.9, -3.6, u)); envelope.rotation.set(u * 0.6, u * 3.0, u * 0.4); envelope.scale.setScalar(1 - u * 0.6); } }

    // --- arena: placar, pulpitos, lances, pregoeiro
    { if (setA === "arena" || Math.abs(t - (placarTex.userData.t || -9)) > 0.5) { desenhaPlacar(t); placarTex.userData.t = t; }
      anima(pregoeiro, t, kf(G.preg_modo, t, 0, 0.01) > 0.5 ? "fala" : "parado"); exprAt(pregoeiro, [[0, "foco"]], t);
      const L = G.lances || []; pulpitos.forEach(pu => { let k = 0; for (const [tk, idx] of L) if (idx === pu.i + 1 && t >= tk) k = Math.max(k, clamp01(1 - (t - tk) / 0.7)); pu.luz.material.emissiveIntensity = 0.2 + 2.5 * k; pu.g.position.y = k * 0.08;
        pu.ck.visible = t >= ev("confere") + pu.i * 0.15 && t < ev("confere") + 3.5; pu.ck.scale.setScalar(Math.max(0.001, pop(t, ev("confere") + pu.i * 0.15, 0.35)));
        if (pu.i === 2) { exprAt(pu.pess, G.expr, t); anima(pu.pess, t, "parado"); } else anima(pu.pess, t + pu.i, "parado");
        const des = pu.i === 0 && t >= ev("arena_fora"); pu.g.visible = !des; pu.masc.position.y = pu.masc.userData.y0 + Math.sin(t * 1.8 + pu.i) * 0.05; });
      let fi = 0; for (const [tk, idx] of L) { const d = t - tk; if (d < 0 || d > 0.55 || fi >= feixes.length) continue; const pu = pulpitos[idx - 1]; const a = new THREE.Vector3(); pu.g.getWorldPosition(a); a.y += 1.3; const b = new THREE.Vector3(450, 4.7, -9.4); const u = smooth(d / 0.45); const p = a.clone().lerp(b, u); const f = feixes[fi++]; f.visible = true; const tail = a.clone().lerp(b, Math.max(0, u - 0.35)); const mid = p.clone().add(tail).multiplyScalar(0.5); f.position.copy(mid).sub(off("arena")); const len = p.distanceTo(tail); f.scale.set(1, Math.max(0.01, len), 1); f.lookAt(p); f.rotateX(Math.PI / 2); f.position.copy(mid).sub(off("arena")); f.material.opacity = 0.95 * (1 - smooth(lin(d, 0.4, 0.55))); }
      for (; fi < feixes.length; fi++) feixes[fi].visible = false; }

    // --- podio
    if (G.podio2) { anima(podio.f2, t + 1, "parado"); podio.fv.userData.salto = 0; anima(podio.fv, t + 2, t >= ev("fv_festa") && t < ev("fv_festa") + 3.5 ? "comemora" : "parado"); podio.f1.visible = false; podio.m1.visible = false; podio[3].g.visible = false; podio.faixa.material.opacity = 0;
      for (const k of [1, 2]) { podio[k].g.scale.set(1, 1, 1); podio[k].g.visible = true; podio[k].g.position.y = 0.012; podio[k].g.rotation.z = 0; }
      if (podio[1].t.userData.p2 !== (t >= ev("p2_sobe"))) { const nv = t >= ev("p2_sobe"); podio[1].t.userData.p2 = nv; retex(podio[1].t, podio[1].t.userData.pinta(1, nv ? "R$ 438 mil" : "R$ 426 mil")); retex(podio[2].t, podio[2].t.userData.pinta(2, nv ? "" : "R$ 438 mil")); }
      const cai = smooth(lin(t, ev("p2_cai"), ev("p2_cai") + 1.0)); podio.f2.position.set(0, podio[1].h + Math.sin(cai * Math.PI) * 0.6 - cai * 3.2, -cai * 1.6); podio.f2.rotation.x = -cai * 0.9; podio.f2.visible = cai < 0.97;
      podio.m2.position.set(podio.f2.position.x, podio.f2.position.y + 2.45, 0.3); podio.m2.visible = podio.f2.visible;
      const sb = smooth(lin(t, ev("p2_sobe"), ev("p2_sobe") + 1.4)); podio.fv.position.set(lerp(-2.7, 0, sb), lerp(podio[2].h, podio[1].h, sb) + Math.sin(sb * Math.PI) * 1.4 + (podio.fv.userData.salto || 0), 0); exprAt(podio.fv, G.expr, t);
      podio.x.visible = inRanges(G.podio_x, t, 0.05) > 0.5; podio.x.position.set(0, 4.4, 1.2); podio.x.scale.setScalar(Math.max(0.001, pop(t, (G.podio_x || [[1e9]])[0][0], 0.35))); }
    else { anima(podio.f1, t, "parado"); anima(podio.f2, t + 1, smooth(lin(t, ev("troca"), ev("troca") + 1.4)) > 0.99 ? "comemora" : "parado"); anima(podio.fv, t + 2, kf(G.fv_modo, t, 0, 0.01) > 1.5 ? "comemora" : (kf(G.fv_modo, t, 0, 0.01) > 0.5 ? "maos_cabeca" : "parado"));
      const sobe = smooth(lin(t, ev("podio"), ev("podio") + 1.2)); for (const k of [1, 2, 3]) { const p = podio[k]; const atraso = (3 - k) * 0.25; const s = smooth(lin(t, ev("podio") + atraso, ev("podio") + atraso + 0.9)); p.g.scale.set(1, Math.max(0.001, s), 1); p.g.visible = s > 0.03; }
      const cai = smooth(lin(t, ev("cai"), ev("cai") + 1.0)); podio[1].g.position.y = -cai * 3.0; podio[1].g.rotation.z = cai * 0.18;
      const troca = smooth(lin(t, ev("troca"), ev("troca") + 1.4));
      const top = (k) => podio[k].h * smooth(lin(t, ev("podio") + (3 - k) * 0.25, ev("podio") + (3 - k) * 0.25 + 0.9));
      // f1 no 1o (cai junto), f2 do 2o para o 1o, voce do 3o para o 2o
      podio.f1.position.set(0, top(1) - cai * 3.0, 0); podio.f1.visible = cai < 0.95; podio.f1.rotation.z = cai * 0.3;
      const p2a = new THREE.Vector3(-2.7, top(2), 0), p2b = new THREE.Vector3(0, podio[1].h, 0); const arco = Math.sin(troca * Math.PI) * 1.4;
      podio.f2.position.set(lerp(p2a.x, p2b.x, troca), lerp(p2a.y, p2b.y, troca) + arco, 0);
      podio.fv.position.set(lerp(2.7, -2.7, troca), lerp(top(3), podio[2].h, troca) + arco, 0);
      podio.m1.position.set(podio.f1.position.x, podio.f1.position.y + 2.45, 0.3); podio.m1.visible = podio.f1.visible; podio.m2.position.set(podio.f2.position.x, podio.f2.position.y + 2.45, 0.3);
      if (troca > 0.99) { podio[1].g.position.y = -3 + 3 * smooth(lin(t, ev("troca") + 1.4, ev("troca") + 2.2)); podio[1].g.rotation.z = 0; }
      { const novo = troca > 0.99; if (podio[1].t.userData.novo !== novo) { podio[1].t.userData.novo = novo;
          const PV2 = G.podio_v || ["R$ 399 mil", "R$ 426 mil", "R$ 438 mil"]; retex(podio[1].t, podio[1].t.userData.pinta(1, novo ? PV2[1] : PV2[0])); retex(podio[2].t, podio[2].t.userData.pinta(2, novo ? PV2[2] : PV2[1])); }
        podio[3].g.visible = !novo || t < ev("troca") + 1.0; if (novo) podio[3].g.scale.y = Math.max(0.001, 1 - smooth(lin(t, ev("troca") + 1.4, ev("troca") + 2.0))); }
      for (const f of [podio.f1, podio.f2, podio.fv]) f.position.y += f.userData.salto || 0; exprAt(podio.fv, G.expr, t);
      const fx = inRanges(G.faixa, t, 0.4); podio.faixa.material.opacity = 0.32 * fx; podio.faixa.scale.y = 0.2 + fx;
      podio.x.visible = inRanges(G.podio_x, t, 0.05) > 0.5; podio.x.scale.setScalar(Math.max(0.001, pop(t, (G.podio_x || [[1e9]])[0][0], 0.35))); }

    // --- raio-x
    { const ab = smooth(lin(t, ev("rx_abre"), ev("rx_abre") + 1.0)); rx.ed.lado.rotation.y = -ab * 1.9; rx.pr.lado.rotation.y = -ab * 1.9;
      const so = smooth(lin(t, ev("rx_sobe"), ev("rx_sobe") + 0.8)); rx.eE.scale.setScalar(Math.max(0.001, pop(t, ev("rx_ed"), 0.4))); rx.eP.scale.setScalar(Math.max(0.001, pop(t, ev("rx_pr"), 0.4)));
      rx.ed.rams.forEach(r => r.position.x = 0.66 + so * 0.0); rx.pr.bord[1].material.opacity = 0.9 * smooth(lin(t, ev("rx_pr"), ev("rx_pr") + 0.3)) * (0.6 + 0.4 * Math.sin(t * 10));
      rx.x.visible = t >= ev("rx_x"); rx.x.scale.setScalar(Math.max(0.001, pop(t, ev("rx_x"), 0.35))); rx.dt.visible = t >= ev("rx_x") + 0.4; rx.dt.scale.setScalar(Math.max(0.001, pop(t, ev("rx_x") + 0.4, 0.35))); }

    // --- habilitacao
    { hb.docs.forEach((d, i) => { const t0 = (G.docs || [])[i] ?? 1e9; d.visible = t >= t0; const u = smooth(lin(t, t0, t0 + 0.6)); d.position.set(lerp(-3 + i * 3, 0.05 + i * 0.12, u), lerp(5.5, 0.86 + i * 0.03, u) + Math.sin(u * Math.PI) * 0.4, lerp(-2.5, 0.1 - i * 0.08, u)); d.rotation.y = lerp(1.2, (i - 1) * 0.08, u); d.rotation.x = 0; });
      const c0 = ev("carimbo"); hb.car.visible = t >= c0 - 0.5 && t < c0 + 1.6; { const d = t - c0; const y = d < 0 ? lerp(3.5, 0.92, smooth(lin(t, c0 - 0.5, c0))) : (d < 0.25 ? 0.92 : lerp(0.92, 3.5, smooth(lin(t, c0 + 0.5, c0 + 1.3)))); hb.car.position.set(0.25, y, 0.2); }
      hb.tinta.visible = t >= c0; hb.tinta.position.set(0.25, 0.97, 0.2); }

    // --- #2: arena (documento inabilitado, certidao FGTS)
    { const i0 = ev("inab"); ar2.doc.visible = t >= i0 - 0.6 && t < ev("inab_fim"); ar2.doc.position.y = 1.12 + (1 - smooth(lin(t, i0 - 0.6, i0 - 0.1))) * 2.5; ar2.selo.visible = t >= i0; ar2.selo.scale.setScalar(Math.max(0.001, pop(t, i0, 0.3)));
      const f0 = ev("fgts_abre"); ar2.fgts.visible = t >= f0 && t < ev("fgts_fecha"); ar2.fgts.scale.setScalar(Math.max(0.001, pop(t, f0, 0.45))); ar2.fgts.position.y = 2.9 + Math.sin(t * 1.4) * 0.05;
      const vencA = t >= ev("fgts_venc"); if (ar2.fgtsTex.userData.v !== vencA) { ar2.fgtsTex.userData.v = vencA; pintaCertidao(ar2.fgtsTex, "FGTS", vencA ? 0.02 : 0.08, vencA ? "vencida" : "ok"); } }
    // --- #2: torre
    { const okT = [ev("t_jur"), ev("t_tec"), ev("t_fis"), ev("t_eco")]; const tudo = ev("torre_ok");
      tr.andares.forEach((a, i) => { const k = Math.max(smooth(lin(t, okT[i], okT[i] + 0.5)), smooth(lin(t, tudo + i * 0.15, tudo + i * 0.15 + 0.4))); const alerta = i === 2 && t >= ev("fgts_pisca") && t < tudo ? 0.5 + 0.5 * Math.sin(t * 9) : 0;
        const foco = Math.round(kf(G.torre_foco, t, -1, 0.01)); a.veu.material.opacity = foco >= 0 && foco !== i ? 0.78 : 0; a.veu.visible = a.veu.material.opacity > 0; a.fita.material.emissiveIntensity = 0.15 + 1.6 * k; a.luz.intensity = 6 * k + (foco === i ? 3 : 0); if (alerta) { a.fita.material.emissive.setHex(0xFF6B5B); a.fita.material.emissiveIntensity = 0.4 + 1.6 * alerta; } else a.fita.material.emissive.setHex(P.lim); });
      const j = smooth(lin(t, ev("jur_ok"), ev("jur_ok") + 0.6)); tr.jlink.scale.x = Math.max(0.001, j); tr.jok.visible = t >= ev("jur_ok") + 0.5; tr.jok.scale.setScalar(Math.max(0.001, pop(t, ev("jur_ok") + 0.5, 0.35)));
      tr.at.forEach((a, k) => { const t0 = ev("at") + k * 0.35; a.visible = t >= t0; a.position.y = 0.9 + k * 0.03 + (1 - smooth(lin(t, t0, t0 + 0.35))) * 1.6; });
      tr.bar.scale.x = Math.max(0.001, 0.62 * smooth(lin(t, ev("barra"), ev("barra") + 1.6)));
      tr.certs.forEach((c, k) => { let lv = c.lv, e = c.e; if (c.n === "FGTS") { if (t >= ev("fgts_recarga")) { lv = 0.08 + 0.9 * smooth(lin(t, ev("fgts_recarga"), ev("fgts_recarga") + 1.0)); e = lv > 0.9 ? "atual" : "ok"; } else if (t >= ev("fgts_venc")) { lv = 0.02; e = "vencida"; } }
        const key = Math.round(lv * 40) + e; if (c.t_.userData.k !== key) { c.t_.userData.k = key; pintaCertidao(c.t_, c.n, lv, e); }
        const t0 = ev("certs") + k * 0.18; c.p.visible = t >= t0; c.p.scale.setScalar(Math.max(0.001, pop(t, t0, 0.4))); if (c.n === "FGTS" && t >= ev("fgts_pisca") && t < ev("fgts_recarga")) c.p.position.y = 1.35 + Math.sin(t * 18) * 0.015; });
      const eq = smooth(lin(t, ev("eco_ok"), ev("eco_ok") + 1.4)); const ang = t < ev("eco_ok") ? 0.22 : 0.22 * (1 - eq) + Math.sin(t * 2) * 0.01 * eq; tr.viga.rotation.z = ang; tr.pratos.forEach(p => p.pg.rotation.z = -ang);
      tr.selo.visible = t >= tudo + 0.7; tr.selo.scale.setScalar(Math.max(0.001, pop(t, tudo + 0.7, 0.45))); }
    // --- #2: linha do tempo e calendario
    { const dil = t >= ev("dil"); const key = dil ? "a" : "v"; if (ln.certTex.userData.k !== key) { ln.certTex.userData.k = key; pintaCertidao(ln.certTex, "FGTS", dil ? 0.98 : 0.02, dil ? "atual" : "vencida"); }
      const s = smooth(lin(t, ev("seta"), ev("seta") + 0.5)); ln.seta.scale.setScalar(Math.max(0.001, s)); ln.setaTxt.visible = s > 0.5; ln.seta.position.x = 2.9 + Math.sin(t * 4) * 0.08 * s;
      ln.x.visible = t >= ev("doc_novo"); ln.x.scale.setScalar(Math.max(0.001, pop(t, ev("doc_novo"), 0.35)));
      ln.dias.forEach((d, k) => { const t0 = (k < 5 ? ev("cal1") : ev("cal2")) + (k % 5) * 0.16; const on = t >= t0; d.material = mat(on ? (k < 5 ? P.lim : 0xF2C94C) : 0x26332D, on ? { emissive: k < 5 ? P.lim : 0xF2C94C, emissiveIntensity: 0.5 } : {}); d.position.y = 0.06 + (on ? Math.max(0, 0.25 * (1 - (t - t0) / 0.3)) : 0); });
      ln.cal.visible = t >= ev("cal_on"); ln.badge.visible = t >= ev("cal_badge"); ln.badge.scale.setScalar(Math.max(0.001, pop(t, ev("cal_badge"), 0.4))); }

    // --- #4: a trilha do pagamento
    { const GT = [ev("g1"), ev("g2"), ev("g3"), ev("g4"), ev("g5")]; tp.gates.forEach((gt, i) => { const k = Math.max(smooth(lin(t, GT[i], GT[i] + 0.5)), smooth(lin(t, ev("tudo") + i * 0.25, ev("tudo") + i * 0.25 + 0.4))); gt.fita.material.emissiveIntensity = 0.15 + 1.8 * k; });
      const sp = smooth(lin(t, ev("assina"), ev("assina") + 1.6)); const kc = Math.round(sp * 30); if (tp.ct.t.userData.k !== kc) { tp.ct.t.userData.k = kc; pintaContrato(tp.ct.t, sp); }
      tp.caneta.visible = t > ev("assina") - 0.6 && t < ev("assina") + 2.2; tp.caneta.position.set(2.45 + sp * 1.1, 1.05 + Math.sin(t * 20) * 0.02 * (sp > 0 && sp < 1 ? 1 : 0), -3.45);
      tp.porta.rotation.y = -1.7 * smooth(lin(t, ev("cofre"), ev("cofre") + 0.7)); tp.moedas.forEach((m, k) => { const t0 = ev("moedas") + k * 0.08; m.visible = t >= t0; m.position.y = 0.045 + Math.floor(k / 3) * 0.08 + (1 - smooth(lin(t, t0, t0 + 0.3))) * 1.5; });
      tp.emp.visible = t >= ev("moedas"); tp.emp.scale.setScalar(Math.max(0.001, pop(t, ev("moedas"), 0.35)));
      const dc = smooth(lin(t, ev("caminhao"), ev("caminhao") + 3.0)); const cx = lerp(11.5, 18.5, dc); tp.cam.position.set(cx, 0.06, 0.4); tp.cam.visible = t >= ev("caminhao") - 0.05; K.animaCaminhao(tp.cam, cx * 0.7);
      const nc = Math.floor(30 * smooth(lin(t, ev("cal30"), ev("cal30") + 3.0))); if (tp.cal.t.userData.k !== nc) { tp.cal.t.userData.k = nc; pintaCal(tp.cal.t, nc); }
      tp.caixas.forEach((c, k) => { const t0 = ev("caixas") + k * 0.12; c.visible = t >= t0; c.position.y = 0.3 + Math.floor(k / 3) * 0.61 + (1 - smooth(lin(t, t0, t0 + 0.3))) * 1.2; });
      anima(tp.fiscal, t, t >= ev("prov") && t < ev("def") + 1.5 ? "fala" : "parado"); exprAt(tp.fiscal, [[0, "foco"]], t);
      tp.prov.visible = t >= ev("prov"); tp.prov.scale.setScalar(Math.max(0.001, pop(t, ev("prov"), 0.35))); tp.def.visible = t >= ev("def"); tp.def.scale.setScalar(Math.max(0.001, pop(t, ev("def"), 0.35)));
      tp.gar.visible = t >= ev("garantia"); tp.gar.scale.setScalar(Math.max(0.001, pop(t, ev("garantia"), 0.45))); tp.gar.position.y = 4.4 + Math.sin(t * 1.5) * 0.06;
      if (!tp.nf.t.userData.k) { tp.nf.t.userData.k = 1; pintaDocP(tp.nf.t, "NOTA FISCAL", "R$ 438.000"); pintaDocP(tp.tr.t, "RECEBIMENTO", "DEFINITIVO"); }
      tp.nf.p.visible = t >= ev("liq") - 0.8; tp.tr.p.visible = t >= ev("liq") - 0.5; tp.liq.visible = t >= ev("liq"); tp.liq.scale.setScalar(Math.max(0.001, pop(t, ev("liq"), 0.35)));
      const passo = [ev("fila1"), ev("fila2"), ev("fila3")].reduce((a, tk) => a + smooth(lin(t, tk, tk + 0.8)), 0);
      tp.fila.forEach((p_, k) => { const pos = k + passo; p_.position.set(31 + 2.0 - (4 - pos) * 0.95 - 0.2, 1.0 + (pos > 4 ? 0.6 : 0), -2.0); p_.visible = pos < 4.6; });
      const v = smooth(lin(t, ev("cai"), ev("cai") + 1.2)) * 438000; const kv = Math.round(v / 1000); if (tp.conta.t.userData.k !== kv) { tp.conta.t.userData.k = kv; pintaConta(tp.conta.t, v); } }

    // --- #3: balao, caminho do recurso, balanca
    { r3.balao.visible = t >= ev("balao") && t < ev("balao_fim"); r3.balao.scale.setScalar(Math.max(0.001, pop(t, ev("balao"), 0.35)));
      const ST = [ev("st1"), ev("st2"), ev("st3"), ev("st4"), ev("st5")];
      rt.est.forEach((e, i) => { const k = smooth(lin(t, ST[i], ST[i] + 0.5)); e.aro.material.emissiveIntensity = 0.2 + 1.6 * k; const dd = [null, "raz_d", "con_d", "preg_d", "aut_d"][i];
        e.dias.forEach((d, j) => { const t0 = dd ? ev(dd) + j * (i === 4 ? 0.12 : 0.35) : 1e9; const on = t >= t0; d.material = mat(on ? (i === 1 ? 0xE0453A : P.lim) : 0x3A4A42, on ? { emissive: i === 1 ? 0xE0453A : P.lim, emissiveIntensity: 0.5 } : {}); d.position.y = e.h + 0.046 + (on ? Math.max(0, 0.2 * (1 - (t - t0) / 0.3)) : 0); }); });
      rt.linhas.forEach((l, i) => { l.scale.x = Math.max(0.001, i < 4 ? smooth(lin(t, ST[i + 1] - 0.6, ST[i + 1])) : smooth(lin(t, ev("destrava") - 0.8, ev("destrava")))); });
      retex(rt.relTex, (g, w, h) => { g.fillStyle = "#F4F6F9"; g.beginPath(); g.arc(w / 2, h / 2, 120, 0, 6.3); g.fill(); g.strokeStyle = "#243D32"; g.lineWidth = 10; g.stroke(); const a = t * 3.2; g.strokeStyle = "#101218"; g.lineWidth = 9; g.beginPath(); g.moveTo(w / 2, h / 2); g.lineTo(w / 2 + Math.sin(a) * 90, h / 2 - Math.cos(a) * 90); g.stroke(); g.lineWidth = 12; g.beginPath(); g.moveTo(w / 2, h / 2); g.lineTo(w / 2 + Math.sin(a / 12) * 60, h / 2 - Math.cos(a / 12) * 60); g.stroke(); });
      rt.porta.rotation.y = -1.5 * (1 - smooth(lin(t, ev("porta"), ev("porta") + 0.5)));
      const rp = smooth(lin(t, ev("raz_escreve"), ev("raz_escreve") + 2.5)), cneg = t >= ev("negado"); const kr = Math.round(rp * 9) + (cneg ? "n" : ""); if (rt.raz.t.userData.k !== kr) { rt.raz.t.userData.k = kr; pintaDoc(rt.raz, rp, cneg); }
      const cp = smooth(lin(t, ev("con_escreve"), ev("con_escreve") + 2.5)); const kc = Math.round(cp * 9); if (rt.con.t.userData.k !== kc) { rt.con.t.userData.k = kc; pintaDoc(rt.con, cp, false); }
      anima(rt.preg, t, t >= ev("st4") && t < ev("st5") ? "fala" : "parado"); exprAt(rt.preg, [[0, "foco"]], t); anima(rt.aut, t + 1, t >= ev("st5") && t < ev("negado") ? "fala" : "parado"); exprAt(rt.aut, [[0, "neutro"]], t); anima(rt.f02, t + 3, "parado");
      const dv = smooth(lin(t, ev("destrava"), ev("destrava") + 0.6)); rt.arco.position.y = 0.35 + dv * 0.3; rt.cad.position.y = 2.0 - smooth(lin(t, ev("destrava") + 0.5, ev("destrava") + 1.3)) * 3.0; rt.cad.visible = rt.cad.position.y > -0.8;
      rt.homol.visible = t >= ev("homolog2"); rt.homol.scale.setScalar(Math.max(0.001, pop(t, ev("homolog2"), 0.35))); rt.amp.rotation.z = t >= ev("suspenso") ? Math.PI * smooth(lin(t, ev("suspenso"), ev("suspenso") + 0.8)) : 0;
      // balanca
      const pd = smooth(lin(t, ev("pesa"), ev("pesa") + 1.4)); const ang = -0.24 * pd + Math.sin(t * 2) * 0.008 * pd; bl.viga.rotation.z = ang; bl.pratos.forEach(p => p.pg.rotation.z = -ang);
      bl.pratos.forEach((p, i) => { const neg = i === 0 && t >= ev("negado"); const k = (i === 0 ? "r" : "c") + (neg ? "n" : ""); if (p.d.t.userData.k !== k) { p.d.t.userData.k = k; pintaDoc(p.d, 1, neg); } });
      bl.chips.forEach((c, k) => { const t0 = ev("chips") + k * 0.9; c.visible = t >= t0; c.scale.setScalar(Math.max(0.001, pop(t, t0, 0.35))); c.position.y = 5.3 + [-0.3, 0.7, 1.7][k] + Math.sin(t * 1.5 + k) * 0.04; });
      bl.fichas.forEach((f, k) => { f.p.visible = t >= ev("fichas_on"); const on = t >= ev("ficha" + (k + 1)); if (f.t.userData.k !== on) { f.t.userData.k = on; pintaFicha(f, on); } f.p.position.y = 1.4 + (on ? Math.max(0, 0.3 * (1 - (t - ev("ficha" + (k + 1))) / 0.35)) : 0); }); }

    // --- confete (homologacao e habilitada)
    let ci = 0; (G.confete || []).forEach(([t0, set, cx, cy, cz]) => { const dt = t - t0; if (dt < 0 || dt > 3.0) return; const o = off(set); for (let k = 0; k < 80 && ci < 160; k++, ci++) { const [r1, r2, r3] = CR[k]; const y = cy + 5 - dt * (2.0 + r1 * 1.4); if (y < 0.05) { conf.setMatrixAt(ci, hidden); continue; } dummy.position.set(o.x + cx + (r1 - 0.5) * 10 + Math.sin(dt * 3 + k) * 0.4, y, o.z + cz + (r2 - 0.5) * 6); dummy.rotation.set(dt * 4 + k, dt * 3 * r3, k); dummy.scale.set(1, 1, 1); dummy.updateMatrix(); conf.setMatrixAt(ci, dummy.matrix); } });
    for (; ci < 160; ci++) conf.setMatrixAt(ci, hidden); conf.instanceMatrix.needsUpdate = true; if (conf.instanceColor) conf.instanceColor.needsUpdate = true;


    // --- dispensa
    { for (const [cc, e] of [[dp.c1, "lim1"], [dp.c2, "lim2"]]) { const k = smooth(lin(t, ev(e), ev(e) + 1.2)); const hgt = Math.max(0.02, cc.alt * k); cc.c.scale.y = hgt; cc.c.position.y = 0.2 + hgt / 2; cc.lb.position.set(0, 0.2 + hgt + 0.95, 0.9); cc.lb.visible = k > 0.05; }
      dp.caixas.forEach((c, k) => { const t0 = ev("soma") + k * 0.55; const u = smooth(lin(t, t0, t0 + 0.45)); c.visible = t >= t0; c.position.y = lerp(7, 0.2 + k * 0.94, u); });
      const passou = t >= ev("soma") + 3 * 0.55 + 0.45; dp.linha.material = mat(passou ? 0xFF6B5B : 0xF4F6F9, { emissive: passou ? 0xFF6B5B : 0x000000, emissiveIntensity: passou ? 0.6 : 0 });
      dp.x.visible = passou; dp.x.scale.setScalar(Math.max(0.001, pop(t, ev("soma") + 3 * 0.55 + 0.5, 0.35)));
      const av = pop(t, ev("aviso"), 0.45); dp.aviso.visible = av > 0.01; dp.aviso.scale.setScalar(Math.max(0.001, av));
      dp.dias.forEach((b, k) => { const t0 = ev("d" + (k + 1)); const on = t >= t0; b.material = mat(on ? P.lim : 0x26332D, on ? { emissive: P.lim, emissiveIntensity: 0.5 } : {}); b.position.y = 0.09 + (on ? Math.max(0, 0.3 * (1 - (t - t0) / 0.3)) : 0); });
      dp.cad.forEach((g, k) => { const kk = pop(t, ev("cadeiras") + k * 0.035, 0.35); g.visible = kk > 0.01; g.scale.setScalar(Math.max(0.001, kk)); }); }

    // --- ata de registro de precos
    { const e = { p: t >= ev("preco") && t < ev("qtd"), q: t >= ev("qtd") && t < ev("assina"), f: t >= ev("assina"), s: smooth(lin(t, ev("assina"), ev("assina") + 1.2)) };
      const k_ = (e.p ? "p" : "") + (e.q ? "q" : "") + (e.f ? "f" : "") + Math.round(e.s * 20); if (at_.docT.userData.k !== k_) { at_.docT.userData.k = k_; pintaAta(e); }
      const ad = pop(t, ev("ata_doc"), 0.5); at_.doc.scale.setScalar(Math.max(0.001, ad)); at_.docFundo.scale.setScalar(Math.max(0.001, ad));
      at_.meses.forEach((b, k) => { const t0 = ev("meses") + k * 0.12; const on = t >= t0; b.material = mat(on ? P.lim : 0x26332D, on ? { emissive: P.lim, emissiveIntensity: 0.45 } : {}); b.position.y = 0.08 + (on ? Math.max(0, 0.25 * (1 - (t - t0) / 0.3)) : 0); });
      at_.mais.visible = t >= ev("mais"); at_.mais.scale.setScalar(Math.max(0.001, pop(t, ev("mais"), 0.4)));
      const fa = pop(t, ev("fantasma"), 0.5); at_.fant.forEach(f => { f.visible = fa > 0.01; f.userData.e.visible = fa > 0.01; f.scale.setScalar(Math.max(0.001, fa)); f.userData.e.scale.setScalar(Math.max(0.001, fa)); });
      const pulso = t >= ev("nao_obr") && t < ev("nao_obr") + 2.5 ? 0.5 + 0.5 * Math.sin((t - ev("nao_obr")) * 8) : 0; at_.fant.forEach(f => f.userData.e.material.opacity = 0.45 + 0.5 * pulso);
      const nf = Math.round(4 * smooth(lin(t, ev("mar"), ev("mar") + 0.6)) + 2 * smooth(lin(t, ev("jun"), ev("jun") + 0.4)) + 6 * smooth(lin(t, ev("p300"), ev("p300") + 0.9)));
      at_.cx.forEach((c, k) => { c.visible = k < nf; });
      at_.tTopo.visible = t >= ev("fantasma"); at_.tTopo.scale.setScalar(Math.max(0.001, pop(t, ev("fantasma"), 0.45)));
      for (const [pl_, e_] of [[at_.pMar, "mar"], [at_.pJun, "jun"], [at_.pFor, "forn"], [at_.pObr, "nao_obr"], [at_.p300, "p300"]]) { pl_.visible = t >= ev(e_) && (pl_ === at_.p300 || t < ev("p300")); pl_.scale.setScalar(Math.max(0.001, pop(t, ev(e_), 0.4))); }
      at_.xObr.visible = t >= ev("obr_x") && t < ev("p300"); at_.xObr.scale.setScalar(Math.max(0.001, pop(t, ev("obr_x"), 0.35)));
      at_.lig.forEach((b, k) => { const s = smooth(lin(t, ev("carona") + k * 0.3, ev("carona") + k * 0.3 + 0.6)); const L_ = b.userData.L * s; b.scale.x = Math.max(0.001, L_); b.rotation.y = b.userData.a; b.position.set(b.userData.x0 + Math.cos(b.userData.a) * L_ / 2, 0.2, b.userData.z0 - Math.sin(b.userData.a) * L_ / 2); b.visible = s > 0.01; });
      at_.orgs.forEach((o, k) => { const kk = pop(t, ev("orgaos") + k * 0.2, 0.45); o.scale.setScalar(Math.max(0.001, kk)); o.visible = kk > 0.01; });
      at_.just.visible = t >= ev("just"); at_.just.scale.setScalar(Math.max(0.001, pop(t, ev("just"), 0.4)));
      for (const [b, e_] of [[at_.okG, "okG"], [at_.okF, "okF"]]) { b.visible = t >= ev(e_); b.scale.setScalar(Math.max(0.001, pop(t, ev(e_), 0.35))); b.position.y = 4.4 + Math.sin(t * 2) * 0.05; }
      const naoF = t >= ev("pode_nao") && t < ev("pode_nao") + 1.6; at_.okF.material.opacity = naoF ? 0.25 + 0.75 * (0.5 + 0.5 * Math.cos((t - ev("pode_nao")) * 12)) : 1;
      at_.ent.forEach((b, k) => { const o = at_.orgs[k % 3]; const t0 = ev("entregas") + k * 0.45; const u = clamp01((t - t0) / 1.2); b.visible = t >= t0 && u < 1; if (!b.visible) return; const a = at_.forn.position; b.position.set(lerp(a.x, o.position.x, u), 0.6 + Math.sin(u * Math.PI) * 3.0, lerp(a.z, o.position.z, u)); b.rotation.set(u * 2, u * 3, 0); });
      for (const [cc, e_] of [[at_.c0, "lc0"], [at_.c1, "lc1"], [at_.c2, "lc2"]]) { const k = smooth(lin(t, ev(e_), ev(e_) + 1.0)); const hgt = Math.max(0.02, cc.alt * k); cc.c.scale.y = hgt; cc.c.position.y = 0.2 + hgt / 2; cc.lb.position.set(0, 0.2 + hgt + 0.95, 0.9); cc.lb.visible = k > 0.05; }
      at_.fic.forEach((f, k) => { const on = t >= ev("f" + (k + 1)); if (f.t_.userData.k !== on) { f.t_.userData.k = on; pintaFic(f, on); } f.p_.position.z = -0.87 + (on ? Math.max(0, 0.3 * (1 - (t - ev("f" + (k + 1))) / 0.35)) : 0); }); }
    // --- #7: plano de contratacoes anual
    if (setA === "plano") { const vis = (o, a, b = 1e9, d = 0.4) => { const k = pop(t, a, d); o.visible = k > 0.01 && t < b; o.scale.setScalar(Math.max(0.001, k)); };
      { const real = t >= ev("real"); const e = { real, n: Math.min(8, Math.max(0, Math.floor((t - ev("lista")) / 0.35) + 1)), hl: t >= ev("hl"), q: smooth(lin(t, ev("q111"), ev("q111") + 0.9)), v: smooth(lin(t, ev("v43"), ev("v43") + 1.2)) };
        const k_ = real ? "r" + e.hl + Math.round(e.q * 111) + "_" + Math.round(e.v * 200) : "g" + e.n; if (pn.lt.userData.k !== k_) { pn.lt.userData.k = k_; pintaLista(e); }
        const kp = pop(t, ev("lista"), 0.5); pn.lista.scale.setScalar(Math.max(0.001, kp)); pn.listaF.scale.setScalar(Math.max(0.001, kp)); vis(pn.ed, ev("edital"), 1e9, 0.5); vis(pn.edF, ev("edital"), 1e9, 0.5); }
      { const X1 = 30, z0 = 4, z1 = 4 - 7 * 2.0; const ua = t >= ev("fim_corrida") ? 1.0 : smooth(lin(t, ev("corre_a"), ev("corre_a") + (ev("para_a") - ev("corre_a")))); const ub = lin(t, ev("corre_b"), ev("corre_b") + 3.4) * 0.62;
        const za = lerp(z0, z1, ua) + (t >= ev("passa") ? -smooth(lin(t, ev("passa"), ev("passa") + 2.6)) * 1.0 : 0), zb = lerp(z0, z1, ub);
        pn.ra.position.set(X1 - 1.5, 0.15, za); pn.ra.rotation.y = Math.PI; anima(pn.ra, t, ua > 0.001 && ua < 0.999 ? "andando" : "parado"); pn.rb.position.set(X1 + 1.5, 0.15, zb); const corr = t >= ev("corre_b") && ub < 0.619; pn.rb.rotation.y = corr ? Math.PI : Math.PI - 0.0; anima(pn.rb, corr ? t * 1.7 : t + 1, corr ? "andando" : "parado");
        pn.tiles.forEach(({ b, k, r }) => { const u = r ? ub : ua, st = r ? ev("corre_b") : ev("corre_a"); const on = t >= st && u * 7 >= k - 0.3; b.material = mat(on ? (r ? 0x6B7A72 : 0x3E8E4F) : 0x26332D); });
        pn.ta.position.set(X1 - 1.5, 2.95, za + 0.1); pn.tb.position.set(X1 + 1.5, 2.95, zb + 0.1); vis(pn.ta, ev("tag_a")); vis(pn.tb, ev("tag_b"), ev("fim_corrida")); 
        pn.ck.forEach((c, k) => { vis(c, ev("ck" + (k + 1)), ev("fim_corrida"), 0.35); c.position.set(X1 - 3.45, 0.9 + k * 0.62, za + 0.3); });
        pn.luz.material.opacity = 0.85 * smooth(lin(t, ev("abre"), ev("abre") + 0.5)); vis(pn.m7, ev("m7")); vis(pn.d26, ev("d26")); }
      { const X2 = 60; pn.set.forEach((g, k) => { const kk = pop(t, ev("s" + k) - 0.15, 0.45); g.visible = kk > 0.01; g.scale.setScalar(Math.max(0.001, kk)); });
        pn.pap.forEach((g, k) => { const t0 = ev("s" + k) + 0.3, u = smooth(lin(t, t0, t0 + 1.1)); g.visible = t >= t0 && t < ev("junta") + 1.0; const s = pn.set[k].position; const j = smooth(lin(t, ev("junta"), ev("junta") + 0.6)); const mx = X2 - 0.95 + k * 0.0, my = 0.83 + k * 0.05, mz = 3.5; g.position.set(lerp(s.x, lerp(mx + k * 0.95 - 0.0, X2 - 0.2, j), u), lerp(2.0, my, u) + Math.sin(u * Math.PI) * 1.8, lerp(s.z + 1.2, mz, u)); g.rotation.y = (1 - u) * 3 + (1 - j) * (k - 1) * -0.06; });
        const kj = pop(t, ev("junta") + 0.55, 0.5); pn.pq.visible = kj > 0.01; pn.pq.scale.setScalar(Math.max(0.001, kj)); anima(pn.comp, t, "parado"); exprAt(pn.comp, [[0, "foco"]], t); }
      { pn.dias.forEach((b, k) => { const t0 = ev("maio") + k * 0.07; const on = k < 15 && t >= t0; b.material = mat(on ? (k === 14 ? P.lim : 0x3E8E4F) : 0x3A4A42, on && k === 14 ? { emissive: P.lim, emissiveIntensity: 0.5 } : {}); });
        const c0 = ev("aprov"); pn.car.visible = t >= c0 - 0.2; const cs = t < c0 ? lerp(2.4, 1, lin(t, c0 - 0.2, c0)) : 1; pn.car.scale.setScalar(cs); vis(pn.reg, ev("regra")); }
      { const m = t >= ev("item") ? 2 : (t >= ev("planos") ? 1 : 0); const c = [ev("c1"), ev("c2"), ev("c3")].filter(x => t >= x).length; const k_ = m + "_" + c; if (pn.pt.userData.k !== k_) { pn.pt.userData.k = k_; pintaPortal(m, c); } }
      { vis(pn.fP, ev("fP"), 1e9, 0.45); vis(pn.fE, ev("fE"), ev("so_plano"), 0.45); vis(pn.dif, ev("dif"), ev("so_plano")); pn.risco.forEach((o, k) => vis(o, ev("r" + (k + 1)), 1e9, 0.35)); }
      pn.mun.forEach((m, k) => { const kk = pop(t, ev("mun") + k * 0.05, 0.4); m.g.visible = kk > 0.01; m.g.scale.setScalar(Math.max(0.001, kk)); const kd = pop(t, ev("mun_d") + k * 0.06, 0.35); m.d.visible = m.on && kd > 0.01; m.d.scale.setScalar(Math.max(0.001, kd)); m.d.position.y = 2.2 + Math.sin(t * 2 + k) * 0.05; });
      pn.fic.forEach((f, k) => { const on = t >= ev("f" + (k + 1)); if (f.t_.userData.k !== on) { f.t_.userData.k = on; pintaFic(f, on); } f.p_.position.z = -0.87 + (on ? Math.max(0, 0.3 * (1 - (t - ev("f" + (k + 1))) / 0.35)) : 0); }); }

    const dio = document.getElementById("dio"); if (dio) dio.classList.toggle("gray", t >= EV.pause_start && t < EV.pause_end);
    renderer.render(scene, cam);
  }
  return { renderAt };
};
