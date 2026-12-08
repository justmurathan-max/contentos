#!/usr/bin/env python3
"""23 Kas yaması (Marka Beyni 1.21): üst barda Shorts bölümü. Uzun videodan alınacak aralıklar orada görülür, kontrol edilir, onaylanır.
Murathan (23 Kas): "şimdi benim shortsları da belirlemem için bir şey olması lazım long form dan hangi aralıklar alınacak o nu da
iyi bir ui ux ile görmem kontrol etmem onaylamam lazım"; taslağı görünce: "shortslar için ayrı bir bölüm yap" [K]. Düzen Claude'un [V].

- Üst barda İnceleme'den sonra Shorts; yanında Murathan'ı bekleyen aday sayısı.
- Solda uzun videolar (bekleyen aday ya da short sayısı). Sağda üstte bütün videonun şeridi: bölüm başları, adaylar blok halinde
  (bekleyen çerçeve, sonra bak kesik çerçeve, onaylı dolu, elenen sönük, seçili kırmızı; mevcut shortların kesitleri koyu dolu).
  Altında aday listesi (no, başlık, ilk cümle, baş, süre, önerilen tarz, durum), seçili adayın 9:16 önizlemesi (uzun videonun
  `vekil916`sı) ve ayrıntısı: neden, önerilen tarz, Kesiti oynat / Başını dinle / Sonunu dinle, baş ve son çubukta ya da script
  üstünde (kelimeye tıklayınca en yakın uç gelir; Kesit ekranının dili), not, Onayla / Sonra bak / Ele. Karar verince sıradaki
  bekleyen adaya geçer; kaydedilmemiş değişiklik aday başına taslakta kalır. En altta videonun shortları durak durak; tıklayınca
  İnceleme'de shortun durağı açılır.
- Kayıt: `kesit/<video>__o<aday> {video, oneri, karar: 'onay'|'sonra'|'ele', bas, son, baslik, not, zaman}`. Claude "devam"da
  onaylananlar için `videolar/short-<no>` açar (OKU, adım 7 ve 13) ve karara `durum: 'yapildi', short` yazar.
- "Kendi aralığını ekle" Yeni kesit ekranını açar (`kesit/<ana>__k<zaman>`, eskisi gibi); bu aralıklar da listede "Senin aralığın".
- Video ekranındaki Shorts yarısı kalır: başlığındaki "Kesit seç" ve boşken aday sayısı bu bölüme götürür; short kartları eskisi
  gibi shortun durağını açar. "Claude'a gidecek" penceresinde kesit kararları "Shorts, <video>" altında; tıklayınca bu bölüm açılır.
Veri gömülü: videonun `kesitOneri` [{id, bas, son, baslik, ilk, neden, tarz}], `shBolum` [{t, ad}], `dokum`, `vekil916` (veri_shorts.py).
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


# ---------- CSS ----------
rep("</style>\n</head>", """.say2{display:inline-grid;place-items:center;min-width:18px;height:18px;margin-left:6px;padding:0 5px;border-radius:9px;background:var(--kirD);color:#fff;font-size:11px;font-weight:700;line-height:1;vertical-align:1px}
.sh{display:grid;grid-template-columns:220px minmax(0,1fr);height:calc(100vh - 52px)}
.sh-liste{background:var(--yuz);border-right:1px solid var(--c1);padding:12px;display:flex;flex-direction:column;gap:2px;overflow:auto}
.sh-orta{overflow:auto;padding:24px 32px 48px;display:flex;flex-direction:column;gap:14px}
.sh-bas{display:flex;align-items:center;gap:10px 14px;flex-wrap:wrap}
.sh-bas h2{margin:0;font-size:28px;line-height:1.1;letter-spacing:-.01em}
.sh-bas .tc{color:var(--sol);font-size:13px}
.sh-ozet{display:flex;gap:6px;flex-wrap:wrap}
.sh-ozet span{display:inline-flex;align-items:center;height:24px;padding:0 10px;border-radius:12px;background:var(--yuz2);font-size:12px;color:var(--ink2)}
.sh-ozet span.sende{background:var(--kirD);color:#fff;font-weight:600}
.sh-bas .sag2{margin-left:auto;display:flex;gap:8px;flex-wrap:wrap}
.sh-serit{padding:22px 0 0}
.sh-cub{position:relative;height:46px;border-radius:6px;background:var(--yuz2)}
.sh-bol{position:absolute;top:-21px;bottom:-4px;border-left:1px solid var(--c3);pointer-events:none}
.sh-bol span{position:absolute;top:0;left:6px;font-size:11px;line-height:14px;color:var(--sol);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.sh-blok{position:absolute;top:7px;bottom:7px;min-width:10px;padding:0;border:1.5px solid var(--sol);border-radius:4px;background:rgba(255,255,255,.04);display:grid;place-items:center;overflow:hidden;font-size:11px;font-weight:700;color:var(--ink2);transition:background .15s,border-color .15s}
.sh-blok:hover{border-color:var(--ink);color:var(--ink)}
.sh-blok.d-sonra{border-style:dashed}
.sh-blok.d-onay{background:var(--ink2);border-color:var(--ink2);color:#111}
.sh-blok.d-short{background:var(--c4);border-color:var(--c4);color:var(--ink)}
.sh-blok.d-ele{opacity:.3}
.sh-blok.d-secili{background:var(--kirD);border-color:var(--kir);color:#fff;opacity:1;z-index:2;box-shadow:0 0 0 3px rgba(224,5,0,.28)}
.sh-cub .oynb{position:absolute;top:-3px;bottom:-3px;width:2px;margin-left:-1px;background:var(--ink);pointer-events:none;z-index:3}
.sh-ket{position:absolute;bottom:-17px;font-size:10px;color:var(--sis);transform:translateX(-50%);white-space:nowrap;pointer-events:none}
.sh-lej{display:flex;gap:6px 16px;flex-wrap:wrap;margin-top:24px;font-size:11px;color:var(--sol)}
.sh-lej span{display:inline-flex;align-items:center;gap:6px}
.sh-lej i{display:inline-block;width:16px;height:10px;border-radius:2px;border:1.5px solid var(--sol)}
.sh-lej i.d-sonra{border-style:dashed}.sh-lej i.d-onay{background:var(--ink2);border-color:var(--ink2)}.sh-lej i.d-short{background:var(--c4);border-color:var(--c4)}.sh-lej i.d-ele{opacity:.3}.sh-lej i.d-secili{background:var(--kirD);border-color:var(--kir)}
.sh-govde{display:grid;grid-template-columns:minmax(250px,320px) auto minmax(0,1fr);gap:24px;align-items:start;margin-top:6px}
.sh-adaylar{list-style:none;margin:0;padding:0 4px 0 0;display:flex;flex-direction:column;gap:6px;max-height:min(62vh,600px);overflow:auto}
.sh-aday{display:grid;grid-template-columns:28px minmax(0,1fr);gap:3px 10px;width:100%;padding:10px 12px;border:1px solid var(--c2);border-radius:8px;background:var(--yuz);text-align:left}
.sh-aday:hover{border-color:var(--c4)}
.sh-aday[aria-current=true]{border-color:var(--kirD);background:var(--kirK)}
.sh-aday .no{grid-row:1/4;align-self:start;width:28px;height:28px;border-radius:50%;display:grid;place-items:center;background:var(--c2);color:var(--ink2);font-size:12px;font-weight:700}
.sh-aday.d-onay .no,.sh-aday.d-acildi .no,.sh-aday.d-senin .no{background:var(--ink2);color:#111}
.sh-aday.d-short .no{background:var(--c4);color:var(--ink)}
.sh-aday[aria-current=true] .no{background:var(--kirD);color:#fff}
.sh-aday b{font-size:14px;line-height:1.3}
.sh-aday .ilk{font-size:12px;color:var(--sol);line-height:1.4;display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden}
.sh-aday .alt{display:flex;flex-wrap:wrap;gap:2px 10px;font-size:11px;color:var(--sis)}
.sh-aday .alt .dr{color:var(--sol);font-weight:600}
.sh-aday .alt .dr.d-bekliyor{color:var(--kir)}
.sh-aday.d-ele{opacity:.5}
.sh-oynk{display:flex;flex-direction:column;gap:10px;align-items:center}
.sh-oyn{height:min(62vh,560px);aspect-ratio:9/16;background:#000;border-radius:10px;overflow:hidden}
.sh-oyn video{width:100%;height:100%;object-fit:cover;display:block}
.sh-tas{display:flex;align-items:center;gap:10px;width:100%}
.sh-tas .tc{font-size:12px;color:var(--sol)}
.sh-ayr{display:flex;flex-direction:column;gap:14px;min-width:0}
.sh-ayr .ust3{display:flex;align-items:center;gap:8px 12px;flex-wrap:wrap}
.sh-ayr h2{margin:0;font-size:22px;line-height:1.2}
.sh-meta{display:flex;flex-wrap:wrap;align-items:center;gap:6px 16px;font-size:13px;color:var(--sol)}
.sh-meta b{color:var(--ink);font-weight:600}
.sh-meta .fark{color:var(--kir)}
.sh-neden{margin:0;font-size:14px;line-height:1.5;color:var(--ink2)}
.sh-etiket{display:inline-flex;align-items:center;height:24px;padding:0 10px;border-radius:12px;border:1px solid var(--c4);font-size:12px;color:var(--ink2);white-space:nowrap}
.sh-etiket.durum{border-color:transparent;background:var(--yuz2)}
.sh-etiket.durum.d-bekliyor{background:var(--kirK);color:var(--kir);box-shadow:inset 0 0 0 1px var(--kirKc)}
.sh-ayr .kst-metin{max-height:26vh}
.sh-ayr .kst-ince{margin-top:24px}
.sh-karar{display:flex;gap:8px;flex-wrap:wrap;align-items:center}
.sh-karar .d2[aria-pressed=true]{border-color:var(--ink2);background:var(--c2)}
.sh-karar .d2.birincil[aria-pressed=true]{background:var(--kirD);border-color:var(--kir);box-shadow:0 0 0 3px rgba(224,5,0,.22)}
.sh-shortlar h3{display:flex;align-items:center;gap:10px;margin:18px 0 12px;font-size:18px}
.sh-sl{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(auto-fill,minmax(260px,1fr));gap:10px}
.sh-sk{display:grid;grid-template-columns:44px minmax(0,1fr);grid-template-rows:auto auto 1fr;gap:6px 12px;width:100%;padding:10px;border:1px solid var(--c2);border-radius:8px;background:var(--yuz);text-align:left}
.sh-sk:hover{border-color:var(--c4)}
.sh-sk .kp{grid-row:1/4;width:44px;height:78px;border-radius:5px;background:var(--yuz2) center/cover no-repeat}
.sh-sk b{font-size:13px;line-height:1.3}
.sh-sk small{font-size:11px;color:var(--sol)}
.sh-sk small.sende{color:var(--kir);font-weight:600}
.sh-dk{display:flex;gap:4px;align-items:center}
.sh-dk i{flex:1;height:4px;border-radius:2px;background:var(--c3)}
.sh-dk i.g{background:var(--ink2)}.sh-dk i.n{background:var(--kirD)}
.sh-bos{padding:28px;border:1px dashed var(--c3);border-radius:10px;color:var(--sol);font-size:14px;line-height:1.6}
.sh-bos .d2{margin-left:8px}
.sbos-y{margin-top:12px;display:flex;align-items:center;gap:12px;flex-wrap:wrap;font-size:14px;color:var(--ink2)}
@media (max-width:1280px){.sh-govde{grid-template-columns:minmax(230px,300px) minmax(0,1fr)}.sh-oynk{grid-column:2;grid-row:1}.sh-ayr{grid-column:1/-1}}
@media (max-width:1100px){.sh{grid-template-columns:minmax(0,1fr);height:auto}.sh-liste{flex-direction:row;border-right:0;border-bottom:1px solid var(--c1);overflow-x:auto}.sh-liste .lg{display:none}.sh-orta{overflow:visible;padding:20px 16px 40px}}
.sek button{white-space:nowrap}
@media (max-width:600px){.sek{overflow-x:auto;scrollbar-width:none}.sek::-webkit-scrollbar{display:none}.sek button{padding:0 5px}.sek .say2{min-width:15px;height:15px;margin-left:3px;padding:0 4px;font-size:10px}}
@media (max-width:700px){.sh-govde{grid-template-columns:minmax(0,1fr)}.sh-oynk{grid-column:auto;grid-row:auto}.sh-oyn{height:62vh}.sh-bol span{display:none}.sh-adaylar{max-height:46vh}}
</style>
</head>""")

# ---------- HTML ----------
rep('<button data-ekran="inceleme">İnceleme</button>',
    '<button data-ekran="inceleme">İnceleme</button><button data-ekran="shorts">Shorts<span class="say2 gizli" id="shSay"></span></button>')
rep('<section class="ekran gizli" id="ek-takvim"',
    '<section class="ekran gizli" id="ek-shorts" aria-label="Shorts"><div class="sh">\n'
    '<nav class="sh-liste" id="shListe" aria-label="Uzun videolar"></nav>\n'
    '<main class="sh-orta">\n<div class="sh-bas" id="shBas"></div>\n<div class="sh-serit" id="shSerit"></div>\n'
    '<div class="sh-govde" id="shGovde"><ol class="sh-adaylar" id="shAday" aria-label="Kesit adayları"></ol>'
    '<div class="sh-oynk"><div class="sh-oyn"><video id="shV" playsinline preload="metadata"></video></div>'
    '<div class="sh-tas"><button class="oynat" id="shOyn" aria-label="Kesiti oynat"><svg id="shIkon" width="14" height="14" viewBox="0 0 14 14" aria-hidden="true"><path d="M3.5 1.8v10.4L12 7z" fill="#050505"/></svg></button><span class="tc" id="shTc"></span></div></div>'
    '<div class="sh-ayr" id="shAyr"></div></div>\n'
    '<div class="sh-bos gizli" id="shBos"></div>\n<section class="sh-shortlar" id="shShortlar" aria-label="Bu videonun shortları"></section>\n'
    '</main></div></section>\n'
    '<section class="ekran gizli" id="ek-takvim"')

# ---------- ekranlar ----------
rep("const EKRANLAR = ['inceleme', 'marka', 'takvim', 'playground'];",
    "const EKRANLAR = ['inceleme', 'shorts', 'marka', 'takvim', 'playground'];")
rep("  if (ad === 'playground') pgCiz(); else $$('#pgSayfa video').forEach(x => { if (!x.paused) x.pause(); });",
    "  if (ad === 'playground') pgCiz(); else $$('#pgSayfa video').forEach(x => { if (!x.paused) x.pause(); });\n"
    "  if (ad === 'shorts') shCiz(); else if (!shv.paused) shv.pause();")

# ---------- veri yenilenince ----------
rep("  else if (kol === 'kesit') { if (G && G.tip === 'kesit') kstSagCiz(); if (G && G.tip === 'pipeline') pipeCiz(); }",
    "  else if (kol === 'kesit') { if (G && G.tip === 'kesit') kstSagCiz(); if (G && G.tip === 'pipeline') pipeCiz(); shYenile(); }")
rep("  VIDEOS_DB = birlestir(docs); videolariYenile();",
    "  VIDEOS_DB = birlestir(docs); videolariYenile(); shYenile();")

# ---------- Claude'a gidecek: kesit kararları Shorts bölümüne ----------
rep("  if (it.kol === 'kesit') return d.short || d.video || '?';",
    "  if (it.kol === 'kesit') return d.karar ? 'shorts:' + d.video : (d.short || d.video || '?');")
rep("function hedefAd(h) {\n",
    "function hedefAd(h) {\n  if (String(h).startsWith('shorts:')) { const x = vbul(h.slice(7)); return 'Shorts, ' + (x ? x.ad : h.slice(7)); }\n")
rep("  if (h === 'playground') { git('playground'); return; }\n  git('inceleme');",
    "  if (h === 'playground') { git('playground'); return; }\n  if (String(h).startsWith('shorts:')) { shAc(h.slice(7)); return; }\n  git('inceleme');")

# ---------- video ekranındaki Shorts yarısı ----------
rep("${x.dokum && x.vekil916 ? `<button class=\"d2 kucuk kst-yeni\" data-yenikesit=\"${esc(x.id)}\">${ARTI}Yeni kesit</button>` : ''}",
    "${x.kesitOneri || (x.dokum && x.vekil916) ? `<button class=\"d2 kucuk kst-yeni\" data-shgit=\"${esc(x.id)}\">Kesit seç${shBekleyen(x) ? `<span class=\"say2\">${shBekleyen(x)}</span>` : ''}</button>` : ''}")
rep("'<div class=\"sbos\" aria-hidden=\"true\"><span></span><span></span><span></span></div><p>Kesitler hazır olunca burada.</p>'",
    "'<div class=\"sbos\" aria-hidden=\"true\"><span></span><span></span><span></span></div>' + (shBekleyen(x) ? `<div class=\"sbos-y\">${shBekleyen(x)} kesit adayı seni bekliyor<button class=\"d2 kucuk birincil\" data-shgit=\"${esc(x.id)}\">Kesitleri seç</button></div>` : '<p>Kesitler hazır olunca burada.</p>')")
rep("document.addEventListener('click', e => { const y = e.target.closest('[data-yenikesit]'); if (y) { const x = vbul(y.dataset.yenikesit); if (x) sec(x, 'kesitler'); } });",
    "document.addEventListener('click', e => {\n"
    "  const y = e.target.closest('[data-yenikesit]'); if (y) { const x = vbul(y.dataset.yenikesit); if (x) { git('inceleme'); sec(x, 'kesitler'); } return; }\n"
    "  const g = e.target.closest('[data-shgit]'); if (g) shAc(g.dataset.shgit);\n});")
rep("window.__pano = { veri, yenile,",
    "window.__pano = { veri, yenile, sh: () => ({ vid: shVid, sec: shSec, bas: shd && shd.bas, son: shd && shd.son, tur: shd && shd.a.tur, durum: shd && shd.a.durum, t: shv.currentTime, paused: shv.paused, src: shv.el.src.split('/').pop() }), shAc: id => shAc(id),")

# ---------- JS ----------
rep("// ---------- ekranlar ----------", r"""// ---------- Shorts bölümü (23 Kas, Marka Beyni 1.21) ----------
const shv = sanalVideo($('#shV'));
let shVid = null, shSec = null, shd = null, shTut = null, shBit = null;
const shTaslak = {};
const SH_PAY = 30;
const SH_TARZ = { t1: 'Tarz 1 · Reklam dili', t2: 'Tarz 2 · Split screen', t3: "Tarz 3 · Hook'ta Berk" };
const SH_DAD = { bekliyor: 'Seni bekliyor', sonra: 'Sonra bakılacak', onay: 'Onaylandı · Claude short açacak', acildi: 'Short açıldı', ele: 'Elendi', senin: "Senin aralığın · Claude'da", short: '' };
const shAcik = () => !$('#ek-shorts').classList.contains('gizli');
const shUzunlar = () => VIDEOS.filter(x => !x.ana && !x.yerel && !x.taslak);
const shSn = t => String(Math.round(t * 10) / 10).replace('.', ',');
const shKarar = (x, id) => bul('kesit', x.id + '__o' + id) || null;
const shSure = x => (x.vekil916 && x.vekil916.sure) || (x.kesim && x.kesim.sure) || 0;
const shNo = id => { const v = vbul(id); return v && v.no ? v.no : String(id || '').replace('short-', ''); };
function shDurum(k) { if (!k || !k.karar) return 'bekliyor'; if (k.karar === 'onay') return k.durum === 'yapildi' && k.short ? 'acildi' : 'onay'; return k.karar === 'ele' ? 'ele' : 'sonra'; }
const shBekleyen = x => (x.kesitOneri || []).filter(o => shDurum(shKarar(x, o.id)) === 'bekliyor').length;
function shShortDurum(v) { const sd = ilkSende(v); return 'Short ' + (v.no || '') + (sd ? ' · ' + SDUR[sd] : v.bitti ? ' · Bitti' : " · Claude'da"); }
function shIlk(x, t) {
  const d = x.dokum; if (!d) return '';
  let i = d.findIndex(w => w[1] >= t - 0.05); if (i < 0) return '';
  const o = []; for (; i < d.length && o.length < 24; i++) { o.push(d[i][0]); if (/[.?!]$/.test(d[i][0])) break; }
  return o.join(' ');
}
// adaylar: Claude'un önerileri, Murathan'ın kendi aralıkları, mevcut shortların kesitleri (zaman sırasıyla)
function shAdaylar(x) {
  const l = [], acilan = new Set();
  (x.kesitOneri || []).forEach(o => {
    const k = shKarar(x, o.id), ay = k && k.bas != null && k.son != null;
    if (k && k.short) acilan.add(k.short);
    l.push({ tur: 'oneri', id: o.id, no: String(+o.id), o, k, bas: ay ? k.bas : o.bas, son: ay ? k.son : o.son, baslik: o.baslik, ilk: o.ilk, durum: shDurum(k) });
  });
  veri.kesit.filter(k => k.yeni && k.video === x.id).forEach(k => {
    if (k.short) acilan.add(k.short);
    l.push({ tur: 'senin', id: k.id, no: 'S', k, bas: k.bas, son: k.son, baslik: 'Senin aralığın', ilk: k.ad || shIlk(x, k.bas), durum: k.durum === 'yapildi' && k.short ? 'acildi' : 'senin' });
  });
  shortlari(x).forEach(v => {
    const g = v.duraklar && v.duraklar.kesit; if (!g || g.bas == null || acilan.has(v.id)) return;
    const kk = bul('kesit', v.id), b = kk ? kk.bas : g.bas;
    l.push({ tur: 'short', id: v.id, no: v.no || '', v, bas: b, son: kk ? kk.son : g.son, baslik: v.alt || v.ad, ilk: shIlk(x, b), durum: 'short' });
  });
  return l.sort((a, b) => a.bas - b.bas);
}
// seçili adayın üzerinde çalışılan baş ve sonu listeye ve şeride yansır
const shA = x => shAdaylar(x).map(q => shd && shd.x.id === x.id && q.id === shd.a.id ? Object.assign({}, q, { bas: shd.bas, son: shd.son }) : q);
const shDuzenlenir = () => !!shd && shd.a.tur === 'oneri' && shd.a.durum !== 'acildi';
const shSimdi = () => JSON.stringify([shd.bas, shd.son, (shd.not || '').trim()]);
function shSayac() { const n = shUzunlar().reduce((t, x) => t + shBekleyen(x), 0), b = $('#shSay'); if (!b) return; b.textContent = n ? String(n) : ''; b.classList.toggle('gizli', !n); }
function shYenile() { shSayac(); if (shAcik()) shCiz(); }
function shAc(id) {
  if (id && vbul(id) && id !== shVid) { if (!shv.paused) shv.pause(); shVid = id; shSec = null; shd = null; }
  git('shorts');
}
function shSecKur(x, a) {
  if (!a) { shd = null; shSec = null; return; }
  shSec = a.id;
  const cB = a.tur === 'oneri' ? a.o.bas : a.bas, cS = a.tur === 'oneri' ? a.o.son : a.son;
  shd = { x, a, bas: a.bas, son: a.son, cB, cS, not: (a.k && a.k.not) || '', kaydir: true };
  shd.kayitli = shSimdi();
  const tk = shTaslak[x.id + '/' + a.id];
  if (tk && shDuzenlenir()) { shd.bas = tk.bas; shd.son = tk.son; shd.not = tk.not; }
  shPen();
  if (x.vekil916) { const vk = x.vekil916; shv.kaynak({ parcalar: vk.parcalar, parcaUz: vk.uz, toplam: vk.sure }); shv.currentTime = shd.bas; }
}
function shPen() { const T = shSure(shd.x) || shd.son + SH_PAY; shd.pen = [Math.max(0, Math.min(shd.bas, shd.cB) - SH_PAY), Math.min(T, Math.max(shd.son, shd.cS) + SH_PAY)]; }
function shTaslakYaz() { const k = shd.x.id + '/' + shd.a.id; if (shSimdi() !== shd.kayitli) shTaslak[k] = { bas: shd.bas, son: shd.son, not: shd.not }; else delete shTaslak[k]; }

function shCiz() {
  const L = shUzunlar();
  if (!shVid || !L.some(x => x.id === shVid)) { const b = L.find(x => shBekleyen(x)) || L.find(x => x.dokum) || L[0]; shVid = b ? b.id : null; shSec = null; shd = null; }
  $('#shListe').innerHTML = '<p class="lg">Uzun videolar</p>' + L.map(x => {
    const n = shBekleyen(x), s = shortlari(x).length;
    const th = x.thumb ? `<span class="k" style="background-image:url('${esc(x.thumb)}')"></span>` : `<span class="k no">${esc(String(x.ad || '?').slice(0, 1).toLocaleUpperCase('tr'))}</span>`;
    const alt = n ? `<span class="sende">${n} aday seni bekliyor</span>` : `<span>${s ? s + ' short' : 'Henüz short yok'}</span>`;
    return `<button class="vid" data-shvid="${esc(x.id)}" aria-current="${x.id === shVid}">${th}<span><b>${esc(x.ad)}</b>${alt}</span></button>`;
  }).join('');
  const x = vbul(shVid);
  if (!x) { $('#shBas').innerHTML = '<h2>Shorts</h2>'; ['#shSerit', '#shShortlar'].forEach(q => { $(q).innerHTML = ''; }); $('#shGovde').classList.add('gizli'); $('#shBos').classList.remove('gizli'); $('#shBos').textContent = 'Henüz uzun video yok.'; return; }
  const A0 = shAdaylar(x);
  if (shSec && !A0.some(a => a.id === shSec)) { shSec = null; shd = null; }
  if (!shSec && A0.length) shSecKur(x, A0.find(a => a.durum === 'bekliyor') || A0[0]);
  else if (shSec && (!shd || shd.x.id !== x.id || shd.a.id !== shSec)) shSecKur(x, A0.find(a => a.id === shSec));
  else if (shd) {   // veri değişti: durum yenilenir; kaydedilmemiş değişiklik yoksa baş ve son kayıttan
    const a = A0.find(q => q.id === shSec), kirli = shSimdi() !== shd.kayitli;
    shd.a = a; shd.x = x;
    if (!kirli) { shd.bas = a.bas; shd.son = a.son; shd.not = (a.k && a.k.not) || ''; }
    shd.kayitli = JSON.stringify([a.bas, a.son, ((a.k && a.k.not) || '').trim()]);   // kayıttaki hali
    shPen();
  }
  const A = shA(x), bos = !A.length;
  shBasCiz(x, A); shSeritCiz(x, A); shAdayCiz(A); shAyrCiz(); shShortlarCiz(x);
  $('#shGovde').classList.toggle('gizli', bos);
  $('#shBos').classList.toggle('gizli', !bos);
  if (bos) $('#shBos').innerHTML = x.dokum && x.vekil916 ? `Bu videoda henüz kesit adayı yok.<button class="d2 kucuk" data-yenikesit="${esc(x.id)}">${ARTI}Kendi aralığını ekle</button>` : "Bu videonun kesit adayları henüz yok. Claude dökümden 30–60 saniyelik aralıklar önerdiğinde burada görünür.";
}
function shBasCiz(x, A) {
  const say = d => A.filter(a => a.durum === d).length, n = say('bekliyor'), on = say('onay') + say('acildi') + say('senin'), so = say('sonra'), el = say('ele'), ns = shortlari(x).length;
  $('#shBas').innerHTML = `<h2>${esc(x.ad)}</h2>${x.sure ? `<span class="tc">${esc(x.sure)}</span>` : ''}<span class="sh-ozet">${n ? `<span class="sende">${n} aday seni bekliyor</span>` : ''}${on ? `<span>${on} onaylı</span>` : ''}${so ? `<span>${so} sonra</span>` : ''}${el ? `<span>${el} elendi</span>` : ''}${ns ? `<span>${ns} short</span>` : ''}</span>` +
    `<span class="sag2">${x.dokum && x.vekil916 ? `<button class="d2 kucuk" data-yenikesit="${esc(x.id)}">${ARTI}Kendi aralığını ekle</button>` : ''}<button class="d2 kucuk" data-shinc="${esc(x.id)}">Videoyu aç</button></span>`;
}
function shSeritCiz(x, A) {
  const T = shSure(x) || Math.max(60, ...A.map(a => a.son)), p = t => (t / T * 100).toFixed(3) + '%';
  let h = '';
  const B = x.shBolum || [], W = ($('#shSerit') && $('#shSerit').clientWidth) || 1000;
  B.forEach((b, i) => { const g = ((i + 1 < B.length ? B[i + 1].t : T) - b.t) / T * W - 12; h += `<span class="sh-bol" style="left:${p(b.t)}"><span style="max-width:${Math.max(8, Math.round(g))}px" title="${esc(b.ad)}">${esc(b.ad)}</span></span>`; });
  const adim = T > 1200 ? 300 : 120;
  for (let t = adim; t < T - adim / 3; t += adim) h += `<span class="sh-ket" style="left:${p(t)}">${kisa(t)}</span>`;
  A.forEach(a => {
    const c = 'sh-blok d-' + (a.durum === 'acildi' || a.durum === 'senin' ? 'onay' : a.durum) + (a.id === shSec ? ' d-secili' : '');
    h += `<button class="${c}" data-shsec="${esc(a.id)}" style="left:${p(a.bas)};width:${((a.son - a.bas) / T * 100).toFixed(3)}%" title="${esc((a.no ? a.no + ' · ' : '') + a.baslik)} · ${kisa(a.bas)}–${kisa(a.son)}" aria-label="${esc(a.baslik)}, ${kisa(a.bas)}">${esc(a.no)}</button>`;
  });
  h += '<span class="oynb gizli" id="shOynb"></span>';
  const var_ = d => A.some(a => a.durum === d);
  $('#shSerit').innerHTML = `<div class="sh-cub" aria-label="Bütün video">${h}</div><div class="sh-lej">${var_('bekliyor') ? '<span><i></i>Seni bekliyor</span>' : ''}${var_('sonra') ? '<span><i class="d-sonra"></i>Sonra bak</span>' : ''}${var_('onay') || var_('acildi') || var_('senin') ? '<span><i class="d-onay"></i>Onaylı</span>' : ''}${var_('short') ? '<span><i class="d-short"></i>Short</span>' : ''}${var_('ele') ? '<span><i class="d-ele"></i>Elendi</span>' : ''}<span><i class="d-secili"></i>Seçili</span></div>`;
}
function shAdayCiz(A) {
  $('#shAday').innerHTML = A.map(a => {
    const d = a.durum, dad = d === 'short' ? shShortDurum(a.v) : d === 'acildi' ? 'Short ' + shNo(a.k.short) + ' açıldı' : SH_DAD[d];
    const tz = a.tur === 'oneri' && SH_TARZ[a.o.tarz] ? SH_TARZ[a.o.tarz].split(' · ')[0] : '';
    return `<li><button class="sh-aday d-${d}" data-shsec="${esc(a.id)}" aria-current="${a.id === shSec}"><span class="no">${esc(a.no)}</span><b>${esc(a.baslik)}</b><span class="ilk">${a.ilk ? '“' + esc(a.ilk) + '”' : ''}</span><span class="alt"><span>${kisa(a.bas)}</span><span>${shSn(a.son - a.bas)} sn</span>${tz ? `<span>${tz}</span>` : ''}<span class="dr d-${d}">${esc(dad)}</span></span></button></li>`;
  }).join('');
  const s = $('#shAday [aria-current="true"]'); if (s) { const l = $('#shAday'), r = s.getBoundingClientRect(), q = l.getBoundingClientRect(); if (r.top < q.top || r.bottom > q.bottom) l.scrollTop += r.top - q.top - 8; }
}
function shAyrCiz() {
  const el = $('#shAyr'); if (!shd) { el.innerHTML = ''; return; }
  const { x, a } = shd, L = shd.son - shd.bas, df = Math.round((L - (shd.cS - shd.cB)) * 10) / 10, duz = shDuzenlenir();
  const durum = a.tur === 'short' ? shShortDurum(a.v) : a.durum === 'acildi' ? `Short ${shNo(a.k.short)} açıldı` : SH_DAD[a.durum];
  const kim = a.tur === 'short' ? a.v.id : a.k && a.k.short;
  let h = `<div class="ust3"><h2>${esc(a.baslik)}</h2><span class="sh-etiket durum d-${a.durum}">${esc(durum)}</span></div>`;
  h += `<div class="sh-meta"><span>Süre <b>${shSn(L)} sn</b>${duz && Math.abs(df) >= 0.1 ? ` <span class="fark">(${df > 0 ? '+' : ''}${shSn(df)} sn)</span>` : ''}</span><span>Videoda ${kz(shd.bas)} – ${kz(shd.son)}</span>${a.tur === 'oneri' && SH_TARZ[a.o.tarz] ? `<span class="sh-etiket">${esc(SH_TARZ[a.o.tarz])} önerisi</span>` : ''}</div>`;
  if (a.tur === 'oneri' && a.o.neden) h += `<p class="sh-neden">${esc(a.o.neden)}</p>`;
  if (duz) {
    const kr = a.k && a.k.karar, ad = { onay: kr === 'onay' ? 'Onaylandı' : 'Onayla', sonra: 'Sonra bak', ele: kr === 'ele' ? 'Elendi' : 'Ele' };
    h += `<div class="sh-karar">${['onay', 'sonra', 'ele'].map(k => `<button class="d2${k === 'onay' ? ' birincil' : ''}" data-shk="${k}" aria-pressed="${kr === k}">${ad[k]}</button>`).join('')}<span class="kst-durum" id="shDurum"></span></div>`;
  } else if (kim && vbul(kim)) h += `<div class="sh-karar"><button class="d2 birincil" data-shac="${esc(kim)}">Shortu aç</button><button class="d2" data-shac="${esc(kim)}" data-durak="kesit">Kesit ekranında düzenle</button></div>`;
  else if (a.tur === 'senin') h += `<div class="sh-karar"><button class="d2" data-yenikesit="${esc(x.id)}">Yeni kesit ekranında aç</button><span class="kst-durum">Claude "devam"da bu aralıktan short açar.</span></div>`;
  else if (a.durum === 'acildi') h += '<p class="sh-neden">Short açıldı; panoya gelince buradan açılır.</p>';
  h += '<div class="kst-dug"><button class="d2" data-sh="oyna">Kesiti oynat</button><button class="d2" data-sh="bas">Başını dinle</button><button class="d2" data-sh="son">Sonunu dinle</button></div>';
  if (duz) h += `<div><div class="kst-cub" id="shCub" aria-label="Kesit aralığı"></div><div class="kst-ince"><span>Başı ${kz(shd.bas)} <button data-shin="bas:-0.2" aria-label="Başı 0,2 sn önce">−</button><button data-shin="bas:0.2" aria-label="Başı 0,2 sn sonra">+</button></span><span>Sonu ${kz(shd.son)} <button data-shin="son:-0.2" aria-label="Sonu 0,2 sn önce">−</button><button data-shin="son:0.2" aria-label="Sonu 0,2 sn sonra">+</button></span>${shd.bas !== shd.cB || shd.son !== shd.cS ? '<span><button data-sh="sifirla">Claude\'un önerisine dön</button></span>' : ''}</div></div>`;
  h += '<div class="kst-metin" id="shMetin"></div>';
  if (duz) h += `<div class="kst-alt"><textarea id="shNot" placeholder="Claude'a not: başlık, tarz, kesim… (kararla birlikte kaydolur)" aria-label="Kesit notu">${esc(shd.not)}</textarea></div>`;
  el.innerHTML = h;
  if (duz) shCubCiz();
  shMetinCiz(); shDurumYaz(); shTcYaz();
}
function shCubCiz() {
  const c = $('#shCub'); if (!c || !shd) return;
  const [a, b] = shd.pen, W = b - a, x = t => ((t - a) / W * 100).toFixed(3) + '%';
  let et = ''; for (let t = Math.ceil(a / 10) * 10; t <= b; t += 10) et += `<span class="ket" style="left:${x(t)}">${kz(t).replace(/,\d$/, '')}</span>`;
  c.innerHTML = `<span class="ilk" style="left:${x(shd.cB)};width:${((shd.cS - shd.cB) / W * 100).toFixed(3)}%"></span><span class="ic" style="left:${x(shd.bas)};width:${((shd.son - shd.bas) / W * 100).toFixed(3)}%"></span>` +
    `<span class="tm" data-shtm="bas" role="slider" tabindex="0" aria-label="Kesitin başı" aria-valuetext="${kz(shd.bas)}" style="left:${x(shd.bas)}"></span><span class="tm" data-shtm="son" role="slider" tabindex="0" aria-label="Kesitin sonu" aria-valuetext="${kz(shd.son)}" style="left:${x(shd.son)}"></span>` +
    `<span class="bas" id="shBasC"></span>${et}`;
  shBasYaz();
}
function shBasYaz() { const b = $('#shBasC'); if (!b || !shd) return; const [a, e] = shd.pen; b.style.left = ((Math.max(a, Math.min(e, shv.currentTime)) - a) / (e - a) * 100) + '%'; }
function shMetinCiz() {
  const el = $('#shMetin'); if (!el || !shd) return;
  const d = shd.x.dokum; if (!d) { el.innerHTML = '<p>Bu videonun dökümü panoda yok.</p>'; return; }
  const [a, b] = shd.pen; let h = '<p>', onceki = null;
  d.forEach((w, i) => {
    if (w[2] < a || w[1] > b) return;
    const ara = onceki != null && w[1] - d[onceki][2] > 1.4;
    if (ara) h += '</p><p>';
    if (onceki == null || ara) h += `<span class="zc">${kz(w[1]).replace(/,\d$/, '')}</span>`;
    const ic = w[1] >= shd.bas - 0.05 && w[2] <= shd.son + 0.05;
    h += `<span class="kw${ic ? ' ic' : ''}" data-shkw="${i}">${esc(w[0])}</span> `;
    onceki = i;
  });
  el.innerHTML = h + '</p>';
  if (shd.kaydir) { shd.kaydir = false; const e = el.querySelector('.kw.ic'); if (e) el.scrollTop += e.getBoundingClientRect().top - el.getBoundingClientRect().top - 44; }
}
function shDurumYaz() {
  const el = $('#shDurum'); if (!el || !shd) return;
  const kirli = shSimdi() !== shd.kayitli, k = shd.a.k;
  let t = '';
  if (kirli) t = k && k.karar ? 'Değiştirdin; kaydetmek için kararını yeniden seç' : 'Değiştirdin; karar verince kaydolur';
  else if (k && k.karar === 'onay') t = 'Claude "devam"da shortu açar; sıradaki durak Tarz';
  else if (k && k.karar === 'sonra') t = 'Listede kalır; istediğin zaman karar verirsin';
  else if (k && k.karar === 'ele') t = 'Elendi; istersen yeniden onaylayabilirsin';
  el.textContent = t; el.classList.toggle('sende', kirli);
}
function shTcYaz() {
  const el = $('#shTc'); if (!el || !shd) return;
  const t = shv.currentTime;
  el.textContent = `${kz(Math.max(0, t - shd.bas))} / ${kz(shd.son - shd.bas)} · videoda ${kz(t)}`;
  $('#shIkon').innerHTML = shv.paused ? PLAY : PAUSE; $('#shOyn').setAttribute('aria-label', shv.paused ? 'Kesiti oynat' : 'Durdur');
  const d = shd.x.dokum;
  if (d) {
    const su = $('#shMetin .kw.su'), i = shv.paused ? -1 : d.findIndex(w => t >= w[1] && t < w[2] + 0.05);
    if (su && +su.dataset.shkw !== i) su.classList.remove('su');
    if (i >= 0) { const e = $(`#shMetin [data-shkw="${i}"]`); if (e) e.classList.add('su'); }
  }
  shBasYaz();
  const ob = $('#shOynb'), T = shSure(shd.x); if (ob && T) { ob.classList.toggle('gizli', shv.paused); ob.style.left = (t / T * 100) + '%'; }
}
function shOyna(a, b) { if (a == null) return; shBit = b; shv.currentTime = a; const p = shv.play(); if (p && p.catch) p.catch(() => {}); requestAnimationFrame(shDongu); }
function shDongu() { if (!shd) return; if (shBit != null && shv.currentTime >= shBit) { shv.pause(); shBit = null; } shTcYaz(); if (!shv.paused) requestAnimationFrame(shDongu); }
function shKelimeSinir(t, uc) { const d = shd.x.dokum || []; let en = null, ed = 1e9; d.forEach(w => { const q = uc === 'bas' ? w[1] : w[2], f = Math.abs(q - t); if (f < ed) { ed = f; en = q; } }); return en == null ? t : Math.round(en * 100) / 100; }
function shAyar(uc, t, sinir) {
  t = sinir ? shKelimeSinir(t, uc) : Math.round(t * 100) / 100;
  const T = shSure(shd.x) || 1e9;
  if (uc === 'bas') shd.bas = Math.max(0, Math.min(t, shd.son - 1)); else shd.son = Math.min(T, Math.max(t, shd.bas + 1));
  const [a, b] = shd.pen;
  if (shd.bas < a + 5 || shd.son > b - 5) shd.pen = [Math.max(0, Math.min(a, shd.bas - SH_PAY)), Math.min(T, Math.max(b, shd.son + SH_PAY))];
  shTaslakYaz(); shDegisti();
}
function shDegisti() { const A = shA(shd.x); shSeritCiz(shd.x, A); shAdayCiz(A); const st = $('#shMetin') ? $('#shMetin').scrollTop : 0; shAyrCiz(); if ($('#shMetin')) $('#shMetin').scrollTop = st; }
function shKararYaz(karar) {
  if (!shDuzenlenir()) return;
  const { x, a } = shd, not = (shd.not || '').trim(), k = a.k;
  if (!(k && k.karar === karar && k.bas === shd.bas && k.son === shd.son && (k.not || '') === not))
    yaz('kesit', x.id + '__o' + a.id, temiz({ video: x.id, oneri: a.id, karar, bas: shd.bas, son: shd.son, baslik: a.o.baslik, not: not || undefined, zaman: simdiISO() }));
  delete shTaslak[x.id + '/' + a.id];
  const A = shAdaylar(x), i = A.findIndex(q => q.id === a.id), n = A.slice(i + 1).concat(A.slice(0, i)).find(q => q.durum === 'bekliyor');
  if (n) { if (!shv.paused) shv.pause(); shSecKur(x, n); } else shSecKur(x, A[i]);
  shCiz();
}
function shSecim(id) {
  const x = vbul(shVid); if (!x) return;
  const a = shAdaylar(x).find(q => q.id === id); if (!a || (shd && shd.a.id === id)) return;
  if (!shv.paused) shv.pause(); shSecKur(x, a); shCiz();
}
$('#shOyn').addEventListener('click', () => { if (!shd) return; if (!shv.paused) { shv.pause(); shTcYaz(); return; } const t = shv.currentTime; shOyna(t >= shd.bas && t < shd.son - 0.3 ? t : shd.bas, shd.son); });
shv.addEventListener('seeked', () => shTcYaz());
shv.addEventListener('pause', () => shTcYaz());
$('#ek-shorts').addEventListener('click', e => {
  const t = e.target;
  const vb = t.closest('[data-shvid]'); if (vb) { if (vb.dataset.shvid !== shVid) { if (!shv.paused) shv.pause(); shVid = vb.dataset.shvid; shSec = null; shd = null; shCiz(); } return; }
  const sb = t.closest('[data-shsec]'); if (sb) { shSecim(sb.dataset.shsec); return; }
  const ac = t.closest('[data-shac]'); if (ac) { const v = vbul(ac.dataset.shac); if (v) { if (!shv.paused) shv.pause(); git('inceleme'); sec(v, ac.dataset.durak || undefined); } return; }
  const inc = t.closest('[data-shinc]'); if (inc) { const v = vbul(inc.dataset.shinc); if (v) { if (!shv.paused) shv.pause(); git('inceleme'); sec(v, 'pipeline'); } return; }
  if (!shd) return;
  const b = t.closest('[data-sh]');
  if (b) {
    const k = b.dataset.sh;
    if (k === 'oyna') shOyna(shd.bas, shd.son);
    else if (k === 'bas') shOyna(shd.bas, Math.min(shd.son, shd.bas + 5));
    else if (k === 'son') shOyna(Math.max(shd.bas, shd.son - 5), shd.son);
    else if (k === 'sifirla') { shd.bas = shd.cB; shd.son = shd.cS; shPen(); shTaslakYaz(); shDegisti(); }
    return;
  }
  const kb = t.closest('[data-shk]'); if (kb) { shKararYaz(kb.dataset.shk); return; }
  const kn = t.closest('[data-shin]'); if (kn) { const [uc, d] = kn.dataset.shin.split(':'); shAyar(uc, shd[uc] + parseFloat(d), false); return; }
  const w = t.closest('[data-shkw]');
  if (w) {
    const q = shd.x.dokum[+w.dataset.shkw];
    if (!shDuzenlenir()) { shv.currentTime = q[1]; return; }
    const orta = (shd.bas + shd.son) / 2;
    if (q[1] < orta) shAyar('bas', q[1], false); else shAyar('son', q[2], false);
    shv.currentTime = q[1] < orta ? shd.bas : Math.max(shd.bas, shd.son - 3);
  }
});
$('#ek-shorts').addEventListener('input', e => { if (shd && e.target.id === 'shNot') { shd.not = e.target.value; shTaslakYaz(); shDurumYaz(); } });
$('#ek-shorts').addEventListener('keydown', e => {
  if (!shd) return;
  const tm = e.target.closest('[data-shtm]');
  if (tm && (e.key === 'ArrowLeft' || e.key === 'ArrowRight')) { e.preventDefault(); const uc = tm.dataset.shtm; shAyar(uc, shd[uc] + (e.key === 'ArrowLeft' ? -1 : 1) * (e.shiftKey ? 1 : 0.1), false); const n = $(`#shCub [data-shtm="${uc}"]`); if (n) n.focus(); }
});
$('#ek-shorts').addEventListener('pointerdown', e => { const tm = e.target.closest('[data-shtm]'); if (!tm || !shd) return; e.preventDefault(); shTut = tm.dataset.shtm; tm.classList.add('tut'); tm.setPointerCapture(e.pointerId); });
$('#ek-shorts').addEventListener('pointermove', e => {
  if (!shTut || !shd) return;
  const c = $('#shCub'), r = c.getBoundingClientRect(), [a, b] = shd.pen;
  const t = a + Math.max(0, Math.min(1, (e.clientX - r.left) / r.width)) * (b - a);
  if (shTut === 'bas') shd.bas = Math.max(0, Math.min(t, shd.son - 1)); else shd.son = Math.max(t, shd.bas + 1);
  const x = q => ((q - a) / (b - a) * 100).toFixed(3) + '%';
  const tm = $(`#shCub [data-shtm="${shTut}"]`); if (tm) tm.style.left = x(shd[shTut]);
  const ic = $('#shCub .ic'); if (ic) { ic.style.left = x(shd.bas); ic.style.width = ((shd.son - shd.bas) / (b - a) * 100).toFixed(3) + '%'; }
  shv.currentTime = shd[shTut];
});
$('#ek-shorts').addEventListener('pointerup', () => { if (!shTut || !shd) return; const uc = shTut; shTut = null; shAyar(uc, shd[uc], true); });
function shShortlarCiz(x) {
  const S = shortlari(x), el = $('#shShortlar');
  if (!S.length) { el.innerHTML = ''; return; }
  el.innerHTML = `<h3>Bu videonun shortları <small class="tc">${S.length}</small></h3><ul class="sh-sl">${S.map(v => {
    const sd = ilkSende(v), dur = sd ? SDUR[sd] : (v.bitti ? 'Bitti' : "Claude'da"), yg = tkKayit(v.id);
    const dk = durakSira(v).map(([d, ad]) => `<i class="${BAR[durakDurum(v, d)]}" title="${ad}: ${DURUM_AD[durakDurum(v, d)]}"></i>`).join('');
    return `<li><button class="sh-sk" data-shac="${esc(v.id)}"${sd ? ` data-durak="${sd}"` : ''}><span class="kp"${v.kapak || v.thumb ? ` style="background-image:url('${esc(v.kapak || v.thumb)}')"` : ''}></span><b>Short ${esc(v.no || '')} · ${esc(v.alt || v.ad)}</b><span class="sh-dk" aria-hidden="true">${dk}</span><small class="${sd ? 'sende' : ''}">${esc(dur)}${yg && yg.gun ? ' · ' + esc(gunKisaG(yg.gun)) : ''}</small></button></li>`;
  }).join('')}</ul>`;
}
shSayac();

// ---------- ekranlar ----------""")

open(P, 'w', encoding='utf-8').write(s)
print('shorts yaması uygulandı:', len(s), 'bayt')
