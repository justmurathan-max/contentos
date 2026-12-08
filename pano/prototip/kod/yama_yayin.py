#!/usr/bin/env python3
"""23 Kas yaması 9: Yayın durağı, yayından sonra izleyici tutma.
Murathan, 22 Kas gece, Claude'un dört önerisine: "hepsi olsun". Öneri 4: "Videonun YouTube'daki izleyici tutma grafiği zaman
çizgisinin üstüne gelir. İzleyicinin bıraktığı ya da geri sardığı yerde hangi kurgu olduğunu görürsün; bundan çıkan dersi Marka
Beyni'ne öneri olarak yazarım."

- Durak tipi `yayin` (#gYay): yayın günü (Takvim'den), izleyici tutma eğrisi videonun katmanlarının üstünde (şerit: Video ya da
  Önizleme durağının `serit`i), Claude'un işaretlediği anlar ve dersler ("Markaya ekle" / "Ekleme").
- Veri `tutma/<video>` (Claude yazar): {video, kaynak, tarih, sure, noktalar: [{t, y}], anlar: [{t0, t1, tur: dusus|artis, fark, ne}],
  dersler: [{metin}], zaman}. Murathan Studio'daki grafiğin ekran görüntüsünü ya da dışa aktarılan dosyayı sağdaki kutuya bırakır
  (`malzeme/<video>__tutma`); Claude "devam"da eğriyi okur. Ders kararı `kararlar/<video>__ders<i> {secim}`.
"""
import os
K = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = os.path.join(K, 'sablon.html')
s = open(P, encoding='utf-8').read()


def rep(old, new):
    global s
    n = s.count(old)
    assert n == 1, (n, old[:90])
    s = s.replace(old, new)


rep(".serit{margin-top:16px;flex:none}",
    """.yay{display:flex;flex-direction:column;gap:18px}
.yay-ust{display:flex;align-items:baseline;gap:14px;flex-wrap:wrap}
.yay-ust h2{font-size:18px;font-weight:600;margin:0}
.yay-ust span{font-size:13px;color:var(--sol)}.yay-ust b{color:var(--ink);font-weight:600}
.yay-ust .d2{padding:3px 10px;font-size:12px}
.yay-graf{position:relative;border-radius:8px;background:var(--yuz);padding:12px 0 6px 124px}
.yay-graf .yet{position:absolute;left:0;width:116px;text-align:right;font-size:10px;color:var(--sis);transform:translateY(-50%)}
.serit .lb[disabled]{color:var(--sol);opacity:1}
.yay-graf svg{display:block;width:100%;height:240px}
.yay-graf .izgara line{stroke:var(--c2);stroke-width:1}
.yay-graf .izgara text,.yay-graf .eksen text{fill:var(--sis);font-size:10px;font-family:inherit}
.yay-graf .egri{fill:none;stroke:var(--ink);stroke-width:2;vector-effect:non-scaling-stroke}
.yay-graf .alan{fill:var(--ink);opacity:.06}
.yay-graf .an{fill:var(--kir);opacity:.14}.yay-graf .an.artis{fill:var(--ink);opacity:.1}
.yay-graf .anetk{fill:var(--kir);font-size:10px;font-weight:600}.yay-graf .anetk.artis{fill:var(--ink2)}
.yay-graf .cizgi{stroke:var(--kir);stroke-width:1;vector-effect:non-scaling-stroke}
.yay-ipucu{position:absolute;top:10px;padding:6px 9px;border-radius:6px;background:var(--c1);border:1px solid var(--c3);font-size:12px;color:var(--ink2);pointer-events:none;white-space:nowrap;transform:translateX(-50%)}
.yay-ipucu b{color:var(--ink)}
.yay-bos{position:absolute;inset:10px 10px 10px 124px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:8px;text-align:center;color:var(--sol);font-size:13px;line-height:1.5;padding:0 40px}
.yay-bos b{color:var(--ink);font-size:14px;font-weight:600}
.yay-kat{margin-top:-6px}
.yay-kat .serit{margin-top:0}
.yay-ders{display:flex;flex-direction:column;gap:10px}
.yay-ders h3{margin:0;font-size:14px;font-weight:600}
.yay-ders ol{margin:0;padding-left:18px;display:flex;flex-direction:column;gap:10px}
.yay-ders li{font-size:14px;line-height:1.5;color:var(--ink2)}
.yay-ders .sat{display:flex;gap:8px;margin-top:6px}
.yay-ders .sat .d2{padding:3px 10px;font-size:12px}
.yay-anlar{display:flex;flex-direction:column;gap:6px;font-size:13px;color:var(--ink2)}
.yay-anlar button{display:flex;gap:10px;align-items:baseline;padding:0;border:0;background:none;color:inherit;text-align:left;font:inherit}
.yay-anlar .chip{flex:none}
.yay-anlar .f{color:var(--kir);font-weight:600;flex:none}.yay-anlar .f.artis{color:var(--ink)}
.serit{margin-top:16px;flex:none}""")

rep('<div class="gor buyu gizli" id="gBilgi"></div>',
    '<div class="gor buyu gizli" id="gBilgi"></div>\n<div class="gor buyu gizli" id="gYay"></div>')
rep("['#gKst', 'kesit']].forEach(([q, tt]) => $(q).classList.toggle('gizli', t !== tt));",
    "['#gKst', 'kesit'], ['#gYay', 'yayin']].forEach(([q, tt]) => $(q).classList.toggle('gizli', t !== tt));")
rep("'pipeline', 'kareler', 'harita', 'kesit'].includes(t));",
    "'pipeline', 'kareler', 'harita', 'kesit', 'yayin'].includes(t));")
rep("  else if (t === 'kesit') kstKur();\n  else bilgiCiz();",
    "  else if (t === 'kesit') kstKur();\n  else if (t === 'yayin') yayCiz();\n  else bilgiCiz();")
rep("'#gHarita', '#gKst'].forEach(q => { $(q).scrollTop = 0; });",
    "'#gHarita', '#gKst', '#gYay'].forEach(q => { $(q).scrollTop = 0; });")
rep("  const l = G && (G.tip === 'oynatici' || G.tip === 'ham') ? (G.eksik || []) : [];",
    "  const l = G && (G.tip === 'oynatici' || G.tip === 'ham' || G.tip === 'yayin') ? (G.eksik || []) : [];")
rep("'sahne', 'deneme', 'denemeNot', 'denemeSonuc', 'kesit'];",
    "'sahne', 'deneme', 'denemeNot', 'denemeSonuc', 'kesit', 'tutma'];")
rep("  else if (kol === 'kesit') {",
    "  else if (kol === 'tutma') { if (G && G.tip === 'yayin') yayCiz(); }\n  else if (kol === 'kesit') {")
rep("  else if (kol === 'kararlar' || kol === 'malzeme') eksik();",
    "  else if (kol === 'kararlar' || kol === 'malzeme') { eksik(); if (G && G.tip === 'yayin') yayCiz(); }")
rep("  if (kol === 'takvim') tkYenile(); else if (takvimAcik()) takvimCiz();",
    "  if (kol === 'takvim') { tkYenile(); if (G && G.tip === 'yayin') yayCiz(); } else if (takvimAcik()) takvimCiz();")

rep("// ---------- zaman çizgisi (şerit, 23 Kas) ----------",
    r"""// ---------- yayın durağı: izleyici tutma (23 Kas) ----------
const AYLAR = ['Ocak', 'Şubat', 'Mart', 'Nisan', 'Mayıs', 'Haziran', 'Temmuz', 'Ağustos', 'Eylül', 'Ekim', 'Kasım', 'Aralık'];
const GUNLER = ['Pazar', 'Pazartesi', 'Salı', 'Çarşamba', 'Perşembe', 'Cuma', 'Cumartesi'];
function yaySerit() { const d = cur.duraklar || {}; return (d.video && d.video.serit) || (d.onizleme && d.onizleme.serit) || null; }
function yayNe(s, t) {
  if (!s) return '';
  const bul_ = id => { const k = s.katmanlar.find(x => x.id === id); return k ? (k.ogeler || []).find(o => t >= o.a && t < o.b) : null; };
  const ust = bul_('ust'), tam = bul_('tam');
  return [tam ? tam.ad : 'Berk', ust ? ust.ad : ''].filter(Boolean).join(', ');
}
function yayKatman(s, T) {
  const x = t => (Math.max(0, Math.min(T, t)) / T * 100).toFixed(3) + '%', w = (a, b) => `calc(${((Math.min(b, T) - Math.max(a, 0)) / T * 100).toFixed(3)}% - 1px)`;
  const L = s.katmanlar.filter(k => (k.ogeler || []).length || (k.isaretler || []).length);
  return `<div class="serit"><div class="ic"><div class="lab">${L.map(k => `<button class="lb" disabled>${esc(k.ad)}</button>`).join('')}</div><div class="trk">` +
    L.map(k => '<div class="sat">' + (k.ogeler || []).map(o => `<span class="bl t-${SRT_RENK[o.tur] || 'a'}" title="${esc(o.ad)}, ${kisa(o.a)}–${kisa(o.b)}" style="left:${x(o.a)};width:${w(o.a, o.b)}"></span>`).join('') +
      (k.isaretler || []).map(m => `<span class="ik" title="${esc(m.ad)}, ${kisa(m.t)}" style="left:${x(m.t)}"></span>`).join('') + '</div>').join('') +
    '</div></div></div>';
}
function yayGun() {
  const k = bul('takvim', cur.id);
  if (!k || !k.gun) return `<span>Takvimde yayın günü yok</span><button class="d2" data-ekran="takvim">Takvim'e git</button>`;
  const d = new Date(k.gun + 'T12:00:00');
  return `<span>Yayın günü <b>${d.getDate()} ${AYLAR[d.getMonth()]} ${GUNLER[d.getDay()]}${k.saat ? ', ' + esc(k.saat) : ''}</b></span>`;
}
function yayCiz() {
  const el = $('#gYay'), td = bul('tutma', cur.id), s = yaySerit(), m = bul('malzeme', anahtar(cur.id, 'tutma'));
  const T = (td && td.sure) || (s && s.sure) || 0;
  let graf = '';
  if (td && (td.noktalar || []).length && T) {
    const N = td.noktalar, ust = Math.max(100, ...N.map(p => p.y)), X = t => t / T * 1000, Y = y => 210 - y / ust * 196;
    const yol = N.map((p, i) => `${i ? 'L' : 'M'}${X(p.t).toFixed(1)},${Y(p.y).toFixed(1)}`).join('');
    const izg = [0, 25, 50, 75, 100].filter(y => y <= ust).map(y => `<line x1="0" x2="1000" y1="${Y(y)}" y2="${Y(y)}"/>`).join('');
    const yet = [0, 25, 50, 75, 100].filter(y => y <= ust).map(y => `<span class="yet" style="top:calc(12px + (100% - 18px) * ${(Y(y) / 232).toFixed(4)})">%${y}</span>`).join('');
    const adim = [30, 60, 120, 300, 600].find(a => T / a <= 10) || 900;
    let eks = ''; for (let t = 0; t <= T; t += adim) eks += `<text x="${Math.max(12, Math.min(988, X(t)))}" y="226" text-anchor="middle">${kisa(t)}</text>`;
    const an = (td.anlar || []).map((a, i) => `<rect class="an${a.tur === 'artis' ? ' artis' : ''}" x="${X(a.t0)}" y="14" width="${Math.max(2, X(a.t1) - X(a.t0))}" height="196"/><text class="anetk${a.tur === 'artis' ? ' artis' : ''}" x="${X(a.t0) + 2}" y="24">${i + 1}</text>`).join('');
    graf = `<svg viewBox="0 0 1000 232" preserveAspectRatio="none" role="img" aria-label="İzleyici tutma eğrisi"><g class="izgara">${izg}</g>${an}<path class="alan" d="${yol}L${X(N[N.length - 1].t)},210L${X(N[0].t)},210Z"/><path class="egri" d="${yol}"/><line class="cizgi gizli" id="yayCiz" x1="0" x2="0" y1="14" y2="210"/><g class="eksen">${eks}</g></svg>${yet}<div class="yay-ipucu gizli" id="yayIpucu"></div>`;
  } else {
    graf = `<svg viewBox="0 0 1000 232" aria-hidden="true"><g class="izgara">${[0, 50, 100].map(y => `<line x1="0" x2="1000" y1="${210 - y * 1.96}" y2="${210 - y * 1.96}"/>`).join('')}</g></svg>` +
      `<div class="yay-bos">${m ? `<b>Tutma verisi geldi: ${esc(m.ad || 'dosya')}</b><span>Claude "devam"da eğriyi okuyup buraya, sahnelerin üstüne yerleştirir.</span>`
        : `<b>İzleyici tutma eğrisi burada görünecek</b><span>Video yayınlandıktan birkaç gün sonra YouTube Studio'da videonun Analiz sayfasındaki izleyici tutma grafiğinin ekran görüntüsünü ya da dışa aktarılan dosyasını sağdaki kutuya bırak. Claude eğriyi okur, düşüş ve artışların olduğu anlarda ekranda ne olduğunu çıkarır.</span>`}</div>`;
  }
  const anlar = td && (td.anlar || []).length ? `<div class="yay-anlar">${td.anlar.map((a, i) => `<button data-yaygit="${a.t0}"><span class="chip">${i + 1} · ${kisa(a.t0)}</span><span class="f${a.tur === 'artis' ? ' artis' : ''}">${a.tur === 'artis' ? '+' : '−'}${esc(String(Math.abs(a.fark || 0)).replace('.', ','))} puan</span><span>${esc(a.ne || yayNe(s, a.t0))}</span></button>`).join('')}</div>` : '';
  const dersler = td && (td.dersler || []).length ? `<div class="yay-ders"><h3>Claude'un çıkardığı dersler</h3><ol>${td.dersler.map((d, i) => {
    const k = bul('kararlar', anahtar(cur.id, 'ders' + i));
    return `<li>${esc(d.metin)}<div class="sat">${['Markaya ekle', 'Ekleme'].map(x => `<button class="d2" data-ders="${i}" data-secim="${x}" aria-pressed="${!!k && k.secim === x}">${x}</button>`).join('')}</div></li>`;
  }).join('')}</ol></div>` : '';
  el.innerHTML = `<div class="yay"><div class="yay-ust"><h2>Yayından sonra</h2>${yayGun()}${td ? `<span>${esc(td.kaynak || '')}${td.tarih ? ', ' + esc(td.tarih) : ''}</span>` : ''}</div>` +
    `<div class="yay-graf" id="yayGraf">${graf}</div>` + (s ? `<div class="yay-kat">${yayKatman(s, T || s.sure)}</div>` : '') + anlar + dersler + '</div>';
}
$('#gYay').addEventListener('click', e => {
  const ek = e.target.closest('[data-ekran]'); if (ek && !ek.closest('nav')) { git(ek.dataset.ekran); return; }
  const d = e.target.closest('[data-ders]');
  if (d) { yaz('kararlar', anahtar(cur.id, 'ders' + d.dataset.ders), { secim: d.dataset.secim, zaman: simdiISO() }); return; }
  const g = e.target.closest('[data-yaygit]');
  if (g) { const x = cur.duraklar && (cur.duraklar.video || cur.duraklar.onizleme) ? (cur.duraklar.video ? 'video' : 'onizleme') : null; if (x) { const t = +g.dataset.yaygit; sec(cur, x); setTimeout(() => { v.currentTime = t; }, 300); } }
});
$('#gYay').addEventListener('pointermove', e => {
  const td = bul('tutma', cur.id), svg = $('#yayGraf svg'), ip = $('#yayIpucu'), cz = $('#yayCiz');
  if (!td || !svg || !ip || !(td.noktalar || []).length) return;
  const r = svg.getBoundingClientRect(), fx = (e.clientX - r.left) / r.width * 1000;
  if (fx < 0 || fx > 1000) { ip.classList.add('gizli'); cz.classList.add('gizli'); return; }
  const T = td.sure || (yaySerit() || {}).sure || 1, t = fx / 1000 * T;
  let p = td.noktalar[0]; for (const q of td.noktalar) if (Math.abs(q.t - t) < Math.abs(p.t - t)) p = q;
  cz.setAttribute('x1', fx); cz.setAttribute('x2', fx); cz.classList.remove('gizli');
  ip.innerHTML = `${kisa(t)} · <b>%${String(Math.round(p.y * 10) / 10).replace('.', ',')}</b> · ${esc(yayNe(yaySerit(), t))}`;
  ip.style.left = (e.clientX - r.left + 124) + 'px'; ip.classList.remove('gizli');
});
$('#gYay').addEventListener('pointerleave', () => { const ip = $('#yayIpucu'), cz = $('#yayCiz'); if (ip) ip.classList.add('gizli'); if (cz) cz.classList.add('gizli'); });

// ---------- zaman çizgisi (şerit, 23 Kas) ----------""")

open(P, 'w', encoding='utf-8').write(s)
print('yayın yaması uygulandı:', len(s), 'bayt')
