#!/usr/bin/env python3
"""22 Kas gece yaması: shortlar uzun videonun içinde; video seçilince pipeline ekranı."""
import os
K = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = os.path.join(K, 'sablon.html')
s = open(P, encoding='utf-8').read()

def rep(old, new):
    global s
    n = s.count(old)
    assert n == 1, (n, old[:90])
    s = s.replace(old, new)

def rep_arasi(bas, son, new):
    global s
    assert s.count(bas) == 1, ('bas', bas[:80])
    i = s.index(bas); j = s.index(son, i)
    s = s[:i] + new + s[j:]

# ---------- CSS ----------
rep(".vid .k{width:56px;height:32px;border-radius:3px;background:var(--yuz2) center/cover no-repeat}\n.vid .k.dikey{background-size:contain}",
    ".vid .k,.srb .k{width:56px;height:32px;border-radius:3px;background:var(--yuz2) center/cover no-repeat}\n.vid .k.dikey,.srb .k.dikey{background-size:contain}")
rep(".vid .k.no{", ".vid .k.no,.srb .k.no{")
rep(".hsbos h3{margin:0;font-size:20px}",
r""".hsbos h3{margin:0;font-size:20px}
/* akış çubuğu: pipeline düğmesi */
.akis{display:grid;grid-template-columns:auto minmax(0,1fr);column-gap:18px;align-items:end}
.abas{height:32px;padding:0 14px;border:1px solid var(--c3);border-radius:16px;background:transparent;color:var(--ink2);font-size:12px;font-weight:600;white-space:nowrap}
.abas:hover{border-color:var(--ink2);color:var(--ink)}
.abas[aria-pressed=true]{background:var(--ink);border-color:var(--ink);color:var(--bg)}
/* pipeline */
#gPipe{overflow:auto;padding:0 8px 12px 0}
.pust{margin-bottom:20px}
.pust h2{margin:0;font-size:28px;line-height:1.1;font-stretch:112%}
.pust p{margin:6px 0 0;font-size:13px;color:var(--sol)}
.pipe{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(8,minmax(0,1fr));gap:6px}
.pk button{display:flex;flex-direction:column;align-items:flex-start;gap:4px;width:100%;height:100%;min-height:118px;padding:12px 10px;border:1px solid var(--c1);border-top:3px solid var(--c2);border-radius:6px;background:var(--yuz);text-align:left}
.pk button:hover{border-color:var(--c4)}
.pk.sende button{border-top-color:var(--kirD);background:#170909}
.pk.gecti button,.pk.onay button,.pk.simdi button{border-top-color:var(--ink2)}
.pk.sirada button{border-top-color:var(--c2)}
.pk.sirada b{color:var(--sol)}
.pk.su button{box-shadow:inset 0 0 0 1px var(--ink2)}
.pn{font-size:11px;color:var(--sis);font-variant-numeric:tabular-nums}
.pk b{font-size:14px}
.pd{font-size:12px;font-weight:600;color:var(--ink2)}
.pd.sende{color:var(--kir)}.pd.sirada{color:var(--sis);font-weight:500}
.pk small{font-size:12px;line-height:1.35;color:var(--sol);overflow-wrap:anywhere}
.psh{margin-top:34px}
.pshb{display:flex;align-items:baseline;gap:12px;flex-wrap:wrap;margin-bottom:6px}
.pshb h3{margin:0;font-size:18px}
.pshb span{font-size:13px;color:var(--sol)}
.shl{list-style:none;margin:0;padding:0}
.sr{display:grid;grid-template-columns:minmax(0,1fr) auto;gap:16px;align-items:center;padding:8px 0;border-top:1px solid var(--c1)}
.sr:last-child{border-bottom:1px solid var(--c1)}
.srb{display:grid;grid-template-columns:56px minmax(0,1fr);gap:12px;align-items:center;padding:0;border:0;background:none;text-align:left}
.srb b{display:block;font-size:14px;font-weight:600;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.srb:hover b{text-decoration:underline;text-underline-offset:4px}
.srb small{display:block;margin-top:2px;font-size:12px;color:var(--sol)}
.sad2{display:flex;gap:4px}
.sd{height:28px;padding:0 10px;border:1px solid var(--c2);border-radius:14px;background:transparent;color:var(--sis);font-size:12px;font-weight:600}
.sd.gecti,.sd.onay,.sd.simdi{border-color:var(--c3);background:var(--sec);color:var(--ink2)}
.sd.sende{border-color:var(--kirD);background:var(--kirK);color:var(--kir)}
.sb{margin:0 0 4px;font-size:13px;font-weight:600;color:var(--sol)}
.bekl{list-style:none;margin:0;padding:0}
.bekl li+li{border-top:1px solid var(--c1)}
.bekl button{display:block;width:100%;padding:9px 0;border:0;background:none;text-align:left}
.bekl b{display:block;font-size:14px;font-weight:600;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.bekl small{display:block;margin-top:1px;font-size:12px;color:var(--kir)}
.bekl button:hover b{text-decoration:underline;text-underline-offset:4px}
.bekbos{margin:0;font-size:13px;color:var(--sol)}""")
rep("#gTarz,#gBilgi,#gHam{overflow:visible;padding:0}\n",
    "#gTarz,#gBilgi,#gHam,#gPipe{overflow:visible;padding:0}\n.pipe{grid-template-columns:repeat(8,minmax(108px,1fr));overflow-x:auto;padding-bottom:4px}\n")
rep("@media (max-width:600px){.tarzlar{",
    "@media (max-width:600px){.sr{grid-template-columns:1fr;gap:8px}.sad2{padding-left:68px;flex-wrap:wrap}.akis{column-gap:10px}.abas{padding:0 10px}}\n@media (max-width:600px){.tarzlar{")

# ---------- HTML ----------
rep('<nav class="akis" id="akis" aria-label="Duraklar"><div class="s" id="akisS" aria-hidden="true"></div><div class="l" id="akisL"></div></nav>',
    '<nav class="akis" id="akis" aria-label="Duraklar"><button class="abas" id="akisBas" aria-pressed="false">Pipeline</button><div class="aici"><div class="s" id="akisS" aria-hidden="true"></div><div class="l" id="akisL"></div></div></nav>')
rep('<div class="gor buyu gizli" id="gHam"></div>',
    '<div class="gor buyu gizli" id="gHam"></div>\n<div class="gor buyu gizli" id="gPipe"></div>')
rep('<div id="sBilgi" class="gizli"></div>',
    '<div id="sBilgi" class="gizli"></div>\n<div id="sPipe" class="gizli"></div>')

# ---------- JS ----------
rep("const DAD = Object.fromEntries(DURAK_L.concat(DURAK_S));",
    "const DAD = Object.fromEntries(DURAK_L.concat(DURAK_S, [['pipeline', 'Pipeline']]));")
rep("const DURUM_AD = { sende: 'Sende', onay: 'Onaylandı', simdi: \"Claude'da\", gecti: 'Geçti', sirada: 'Sırada' };",
    "const DURUM_AD = { sende: 'Sende', onay: 'Onaylandı', simdi: \"Claude'da\", gecti: 'Geçti', sirada: 'Sırada' };\n"
    "const pipeVar = x => !!x && !x.ana && !x.yerel;\n"
    "const durakG = (x, d) => d === 'pipeline' ? { tip: 'pipeline', surumId: 'pipeline' } : ((x.duraklar && x.duraklar[d]) || { tip: 'bilgi', surumId: '-' });\n"
    "const shortlari = x => VIDEOS.filter(v => v.ana && v.ana === x.id);\n"
    "const sendeMi = x => durakSira(x).some(([d]) => durakDurum(x, d) === 'sende');")

# liste: yalnız uzun videolar; short açıksa ana video işaretli
rep("""  if (s.length) return ['sende', 'Sende: ' + s.join(', ')];
  if (x.bitti) return ['', 'Bitti'];""",
"""  const sh = x.ana ? 0 : shortlari(x).filter(sendeMi).length;
  if (sh) s.push(sh + ' short');
  if (s.length) return ['sende', 'Sende: ' + s.join(', ')];
  if (x.bitti) return ['', 'Bitti'];""")
rep("""    return `<button class="vid" data-id="${esc(x.id)}" aria-current="${!!cur && x.id === cur.id}">${th}<span><b>${esc(x.dikey && x.alt ? x.no + ' ' + x.alt : x.ad)}</b><span class="${k}">${esc(a)}</span></span></button>`;
  };
  const uzun = VIDEOS.filter(x => !x.dikey), sh = VIDEOS.filter(x => x.dikey);
  $('#liste').innerHTML = `<button class="yenib" id="yeniBtn" aria-current="${!!(cur && cur.yerel)}">${ARTI}Yeni video</button><p class="lg">Videolar</p>${uzun.map(vid).join('')}${sh.length ? `<p class="lg">Shortlar</p>${sh.map(vid).join('')}` : ''}`;""",
"""    return `<button class="vid" data-id="${esc(x.id)}" aria-current="${!!cur && (x.id === cur.id || x.id === cur.ana)}">${th}<span><b>${esc(x.ad)}</b><span class="${k}">${esc(a)}</span></span></button>`;
  };
  $('#liste').innerHTML = `<button class="yenib" id="yeniBtn" aria-current="${!!(cur && cur.yerel)}">${ARTI}Yeni video</button><p class="lg">Videolar</p>${VIDEOS.filter(x => !x.ana).map(vid).join('')}`;""")

# sec: uzun videoda varsayılan pipeline
rep("""  const sira = durakSira(x).map(([d]) => d), a = akisK(x);
  let d = durak && sira.includes(durak) ? durak : null;
  if (!d) d = x.duraklar && x.duraklar[x.varsayilan] ? x.varsayilan : (a && sira.includes(a) ? a : sira[0]);
  cur = x; gor = d; G = (x.duraklar && x.duraklar[d]) || { tip: 'bilgi', surumId: '-' };""",
"""  const sira = durakSira(x).map(([d]) => d), a = akisK(x);
  let d = durak === 'pipeline' && pipeVar(x) ? 'pipeline' : (durak && sira.includes(durak) ? durak : null);
  if (!d) d = pipeVar(x) ? 'pipeline' : (x.duraklar && x.duraklar[x.varsayilan] ? x.varsayilan : (a && sira.includes(a) ? a : sira[0]));
  cur = x; gor = d; G = durakG(x, d);""")
rep("  [['#gOyn', 'oynatici'], ['#gKesim', 'kesim'], ['#gSes', 'ses'], ['#gTarz', 'tarz'], ['#gBilgi', 'bilgi'], ['#gHam', 'ham']].forEach",
    "  [['#gOyn', 'oynatici'], ['#gKesim', 'kesim'], ['#gSes', 'ses'], ['#gTarz', 'tarz'], ['#gBilgi', 'bilgi'], ['#gHam', 'ham'], ['#gPipe', 'pipeline']].forEach")
rep("  $('#orta').classList.toggle('dolu', ['kesim', 'ses', 'tarz', 'bilgi', 'ham'].includes(t));",
    "  $('#orta').classList.toggle('dolu', ['kesim', 'ses', 'tarz', 'bilgi', 'ham', 'pipeline'].includes(t));")
rep("  $('#sBilgi').classList.toggle('gizli', t !== 'ham');",
    "  $('#sBilgi').classList.toggle('gizli', t !== 'ham');\n  $('#sPipe').classList.toggle('gizli', t !== 'pipeline');")
rep("  else if (t === 'ham') hamCiz();\n  else bilgiCiz();\n  ['#gTarz', '#gBilgi', '#gHam'].forEach",
    "  else if (t === 'ham') hamCiz();\n  else if (t === 'pipeline') pipeCiz();\n  else bilgiCiz();\n  ['#gTarz', '#gBilgi', '#gHam', '#gPipe'].forEach")
rep("""  const s = G.tip === 'bilgi' ? DURUM_AD[durakDurum(cur, gor)] : (G.surum || '');""",
    """  const a = akisK(cur), s = G.tip === 'bilgi' ? DURUM_AD[durakDurum(cur, gor)] : G.tip === 'pipeline' ? (a ? 'Şu an ' + (DAD[a] || a) : '') : (G.surum || '');""")

# canlı yenileme
rep("""  cur = y; G = (y.duraklar && y.duraklar[gor]) || { tip: 'bilgi', surumId: '-' };
  if (G.tip !== eskiTip""", """  cur = y; G = durakG(y, gor);
  if (G.tip !== eskiTip""")
rep("""  if (G.tip === 'bilgi') bilgiCiz();
  else if (G.tip === 'ham' && !hamDuzenle && !cur.yerel) hamCiz();""",
"""  if (G.tip === 'bilgi') bilgiCiz();
  else if (G.tip === 'pipeline') pipeCiz();
  else if (G.tip === 'ham' && !hamDuzenle && !cur.yerel) hamCiz();""")
rep("  else if (kol === 'tarz') { if (G && G.tip === 'tarz') tarzCiz(); }",
    "  else if (kol === 'tarz') { if (G && G.tip === 'tarz') tarzCiz(); liste(); gorunumYenile(); }")
rep("  else if (kol === 'ses') { if (G && G.tip === 'ses') sesCiz(); }",
    "  else if (kol === 'ses') { if (G && G.tip === 'ses') sesCiz(); gorunumYenile(); }")

# akış çubuğu: soldaki düğme
rep("""  el.classList.remove('gizli'); el.style.setProperty('--n', sira.length);""",
"""  el.classList.remove('gizli'); el.style.setProperty('--n', sira.length);
  const b = $('#akisBas'), ana = cur.ana ? vbul(cur.ana) : null;
  b.classList.toggle('gizli', !pipeVar(cur) && !ana);
  b.textContent = ana ? '← ' + ana.ad : 'Pipeline';
  b.setAttribute('aria-pressed', String(gor === 'pipeline'));
  b.setAttribute('aria-label', ana ? ana.ad + ' pipeline\\'ına dön' : 'Pipeline');""")

# bilgi ve ham özetinde yol listesi yok (pipeline ekranı var); formda kalır
rep("""<dt>Kilit</dt><dd>${esc(b.k)}</dd>` : ''}</dl></div>${yolHtml()}`;""",
    """<dt>Kilit</dt><dd>${esc(b.k)}</dd>` : ''}</dl></div>`;""")
rep("  $('#gHam').innerHTML = html + '</div>' + yolHtml();",
    "  $('#gHam').innerHTML = html + '</div>';")
rep("  await yaz('yeni', id, govde);\n  sec(vbul(id), 'ham');",
    "  await yaz('yeni', id, govde);\n  sec(vbul(id), 'pipeline');")

# Claude'a gidecek: short adları ana videoyla
rep("""  const x = vbul(h); if (x) return x.dikey && x.alt ? x.no + ' ' + x.alt : x.ad;""",
    """  const x = vbul(h); if (x) { const a = x.ana && vbul(x.ana); return a ? a.ad + ', Short ' + x.no : x.ad; }""")

# pipeline ekranı
rep("// ---------- durak bilgisi ve yol ----------",
r"""// ---------- pipeline: uzun video ve ondan çıkan shortlar ----------
function durakDetay(x, d) {
  const g = x.duraklar && x.duraklar[d];
  if (!g) return BILGI[d].o;
  const p = [];
  if (g.surum && !(g.tip === 'ham' && x.taslak)) p.push(g.surum);
  if (g.tip === 'ham' && x.taslak) p.push('Form gönderildi');
  if (g.tip === 'kesim' && x.kesim) p.push(x.kesim.kesimler.length + ' kesim önerisi');
  if (g.tip === 'ses' && x.ses) p.push(x.ses.turler.filter(t => { const k = bul('ses', anahtar(x.id, t.k)); return k && k.secim; }).length + '/' + x.ses.turler.length + ' ses seçili');
  if (g.eksik && g.eksik.length) p.push(g.eksik.length + ' malzeme bekleniyor');
  return p.join(', ') || BILGI[d].o;
}
function bekleyenler(x) {
  const l = [];
  durakSira(x).forEach(([d, ad]) => { if (durakDurum(x, d) === 'sende') l.push({ id: x.id, d, b: ad, s: durakDetay(x, d) }); });
  shortlari(x).forEach(v => durakSira(v).forEach(([d, ad]) => { if (durakDurum(v, d) === 'sende') l.push({ id: v.id, d, b: v.no + ' ' + (v.alt || v.ad), s: 'Short, ' + ad }); }));
  return l;
}
function pipeCiz() {
  const x = cur, a = akisK(x), sh = shortlari(x), shS = sh.filter(sendeMi).length;
  const ust = [x.sure, x.taslak ? 'Claude bakacak' : ''].filter(Boolean).join(', ');
  const kart = ([d, ad], i) => { const st = durakDurum(x, d); return `<li class="pk ${st}${d === a ? ' su' : ''}"><button data-gor="${d}"><span class="pn">${i + 1}</span><b>${ad}</b><span class="pd ${st}">${DURUM_AD[st]}</span><small>${esc(durakDetay(x, d))}</small></button></li>`; };
  const satir = v => `<li class="sr"><button class="srb" data-short="${esc(v.id)}">${v.thumb ? `<span class="k dikey" style="background-image:url('${esc(v.thumb)}')"></span>` : `<span class="k no">${esc(v.no || '')}</span>`}<span><b>${esc((v.no ? v.no + ' ' : '') + (v.alt || v.ad))}</b><small>${esc([v.sure, v.bitti ? 'Bitti' : ''].filter(Boolean).join(', '))}</small></span></button><span class="sad2">${DURAK_S.map(([d, ad]) => { const st = durakDurum(v, d); return `<button class="sd ${st}" data-short="${esc(v.id)}" data-gor="${d}" aria-label="${esc(ad)}: ${DURUM_AD[st]}">${ad}</button>`; }).join('')}</span></li>`;
  $('#gPipe').innerHTML = `<div class="pust"><h2>${esc(x.ad)}</h2>${ust ? `<p>${esc(ust)}</p>` : ''}</div><ol class="pipe">${durakSira(x).map(kart).join('')}</ol>` +
    `<section class="psh"><div class="pshb"><h3>Shorts</h3>${sh.length ? `<span>${sh.length} short${shS ? `; ${shS} tanesi seni bekliyor` : ''}</span>` : ''}</div>` +
    (sh.length ? `<ol class="shl">${sh.map(satir).join('')}</ol>` : '<p class="bos">Bu videodan henüz short çıkmadı. Claude kesit önerince burada listelenir; hangilerinin short olacağını sen seçersin.</p>') + '</section>';
  const l = bekleyenler(x);
  $('#sPipe').innerHTML = `<h3 class="sb">Seni bekleyenler</h3>${l.length ? `<ul class="bekl">${l.map(it => `<li><button data-git2="${esc(it.id)}" data-gor="${it.d}"><b>${esc(it.b)}</b><small>${esc(it.s)}</small></button></li>`).join('')}</ul>` : '<p class="bekbos">Şu an seni bekleyen bir şey yok.</p>'}`;
}

// ---------- durak bilgisi ve yol ----------""")

# olaylar
rep("// ---------- olaylar: Claude'a gidecek, genel not, tarz, yeni video, hızlı seçim ----------",
r"""// ---------- olaylar: pipeline ----------
$('#gPipe').addEventListener('click', e => {
  const s = e.target.closest('[data-short]'); if (s) { sec(vbul(s.dataset.short), s.dataset.gor || undefined); return; }
  const k = e.target.closest('[data-gor]'); if (k) sec(cur, k.dataset.gor);
});
$('#sPipe').addEventListener('click', e => { const b = e.target.closest('[data-git2]'); if (b) sec(vbul(b.dataset.git2), b.dataset.gor); });
$('#akisBas').addEventListener('click', () => { if (cur.ana) sec(vbul(cur.ana), 'pipeline'); else if (pipeVar(cur)) sec(cur, 'pipeline'); });

// ---------- olaylar: Claude'a gidecek, genel not, tarz, yeni video, hızlı seçim ----------""")

rep("window.__pano = { veri, yenile, durum: () => ({ video: cur.id, gor, tip: G && G.tip }),",
    "window.__pano = { veri, yenile, durum: () => ({ video: cur.id, gor, tip: G && G.tip, ana: cur.ana || null }),")

open(P, 'w', encoding='utf-8').write(s)
print('pipeline tamam', len(s))
