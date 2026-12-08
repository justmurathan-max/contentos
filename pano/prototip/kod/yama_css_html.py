#!/usr/bin/env python3
"""22 Kas akşam yaması, 1. kısım: CSS ve HTML (Claude'a gidecek, genel not, yeni video, shortlar, hızlı seçim)."""
import os
K = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = os.path.join(K, 'sablon.html')
s = open(P, encoding='utf-8').read()

def rep(old, new):
    global s
    n = s.count(old)
    assert n == 1, (n, old[:80])
    s = s.replace(old, new)

rep(".akis .s,.akis .l{display:grid;grid-template-columns:repeat(7,minmax(0,1fr));column-gap:4px}",
    ".akis .s,.akis .l{display:grid;grid-template-columns:repeat(var(--n,8),minmax(0,1fr));column-gap:4px}")
rep(".akis .l{margin-top:8px;font-size:12px;color:var(--sis)}",
    ".akis .l{margin-top:8px;font-size:12px;color:var(--sis)}.akis .l>*{overflow:hidden;text-overflow:ellipsis;white-space:nowrap}")
rep(".vid b{display:block;font-size:13px}",
    ".vid b{display:block;font-size:13px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}")

CSS = r""".notlar li{flex-wrap:wrap}
.notlar .nd.cevap{color:var(--ink2)}
.chip.gri{background:var(--yuz2);color:var(--sol);box-shadow:inset 0 0 0 1px var(--c3)}
/* üst bant: Claude'a gidecek */
.kutub{margin-left:auto;display:flex;align-items:center;gap:8px;height:34px;padding:0 5px 0 12px;border:1px solid var(--c2);border-radius:17px;background:transparent;color:var(--ink2);font-size:13px;font-weight:600;white-space:nowrap}
.kutub[aria-expanded=true]{border-color:var(--c4);background:var(--sec)}
.kutub .say{min-width:24px;height:24px;padding:0 7px;border-radius:12px;background:var(--c1);color:var(--sol);font-size:12px;display:grid;place-items:center;font-variant-numeric:tabular-nums}
.kutub.dolu .say{background:var(--ink);color:var(--bg)}
.kutub .soru{height:24px;padding:0 9px;border-radius:12px;background:var(--kirD);color:#fff;font-size:12px;display:grid;place-items:center}
.kutub .kisa{display:none}
.kpop{position:fixed;top:58px;right:12px;z-index:30;width:min(420px,calc(100vw - 24px));max-height:calc(100vh - 76px);overflow:auto;padding:18px;border:1px solid var(--c2);border-radius:10px;background:var(--yuz);box-shadow:0 20px 60px rgba(0,0,0,.65)}
.kpop section+section{margin-top:16px;padding-top:14px;border-top:1px solid var(--c1)}
.kpop h3{margin:0 0 6px;font-size:13px;font-weight:600;color:var(--sol)}
.kpop ul{list-style:none;margin:0;padding:0}
.kpop li+li{border-top:1px solid var(--c1)}
.kgrup{display:flex;align-items:baseline;justify-content:space-between;gap:16px;width:100%;padding:9px 0;border:0;background:none;text-align:left}
.kgrup b{font-size:14px;font-weight:600}
.kgrup span{font-size:13px;color:var(--ink2);text-align:right}
.kgrup:hover b{text-decoration:underline;text-underline-offset:4px}
.kpop p{margin:8px 0 0;font-size:13px;line-height:1.45;color:var(--ink2)}
.kpop p.son{margin-top:0;font-size:12px;color:var(--sol)}
.ksoru{padding:10px 0}
.ksoru .ne{display:block;padding:0;border:0;background:none;font-size:12px;color:var(--sol);text-align:left;text-decoration:underline dotted var(--c4);text-underline-offset:4px}
.ksoru .not{display:block;margin-top:4px;font-size:13px;color:var(--ink2)}
.ksoru .q{display:block;margin-top:6px;font-size:14px;line-height:1.4}
.yanit{display:flex;gap:6px;margin-top:8px;flex-basis:100%}
.yanit input{flex:1;height:34px;padding:0 10px;border:1px solid var(--c3);border-radius:6px;background:var(--bg);color:var(--ink);font:inherit;font-size:13px}
.yanit input::placeholder{color:var(--sis)}
.yanit .d2{height:34px}
/* liste */
.lg{margin:16px 8px 4px;font-size:12px;font-weight:600;color:var(--sol)}
.yenib{display:flex;align-items:center;justify-content:center;gap:8px;width:100%;height:38px;margin-bottom:2px;flex:none;padding:0 12px;border:1px dashed var(--c4);border-radius:6px;background:transparent;color:var(--ink2);font-size:13px;font-weight:600}
.yenib:hover{border-style:solid}
.yenib[aria-current=true]{border-style:solid;border-color:var(--ink2);background:var(--sec);color:var(--ink)}
.vid .k.no{display:grid;place-items:center;background:var(--yuz2);box-shadow:inset 0 0 0 1px var(--c2);color:var(--sol);font-size:12px;font-weight:700;font-variant-numeric:tabular-nums}
.vid span span.sende{color:var(--kir)}
/* not: bu ana ya da genel */
.cps{display:flex;gap:4px}
.cp{height:24px;padding:0 8px;border:0;border-radius:4px;background:var(--yuz2);box-shadow:inset 0 0 0 1px var(--c3);color:var(--sol);font-size:12px;font-weight:600;font-variant-numeric:tabular-nums}
.cp[aria-pressed=true]{background:var(--kirK);box-shadow:inset 0 0 0 1px var(--kirKc);color:var(--kir)}
/* durak bilgisi ve yol */
.bilgi{max-width:680px}
.bdur{display:inline-block;margin-bottom:12px;padding:2px 8px;border-radius:4px;background:var(--sec);box-shadow:inset 0 0 0 1px var(--c3);color:var(--ink2);font-size:12px;font-weight:600}
.bdur.sende{background:var(--kirK);box-shadow:inset 0 0 0 1px var(--kirKc);color:var(--kir)}
.bilgi h2{margin:0 0 12px;font-size:28px;line-height:1.1;font-stretch:112%}
.bek{margin:0 0 16px;font-size:15px;line-height:1.5;color:var(--ink2);max-width:60ch}
.kim{display:grid;grid-template-columns:64px minmax(0,1fr);gap:10px 16px;margin:0;font-size:15px;line-height:1.5}
.kim dt{padding-top:2px;font-size:13px;color:var(--sol)}
.kim dd{margin:0;color:var(--ink2)}
.kim.genis{grid-template-columns:128px minmax(0,1fr);margin-top:20px;font-size:14px}
.kim.dar{grid-template-columns:52px minmax(0,1fr);font-size:13px}
.yolb{margin:32px 0 6px;font-size:13px;font-weight:600;color:var(--sol)}
.yol{list-style:none;margin:0;padding:0;max-width:680px}
.yol li{border-top:1px solid var(--c1)}
.yol li:last-child{border-bottom:1px solid var(--c1)}
.ys{display:grid;grid-template-columns:24px minmax(0,1fr) auto;gap:12px;align-items:baseline;width:100%;padding:10px 0;border:0;background:none;text-align:left}
button.ys:hover b{text-decoration:underline;text-underline-offset:4px}
.ys .n{font-size:12px;color:var(--sis);font-variant-numeric:tabular-nums}
.ys b{font-size:14px;font-weight:600}
.ys small{display:block;margin-top:2px;font-size:12px;color:var(--sol)}
.ys .d{font-size:12px;color:var(--sol);white-space:nowrap}
.ys .d.sende{color:var(--kir);font-weight:600}
.ys .d.simdi{color:var(--ink)}
.yol li.bu .ys b{text-decoration:underline;text-decoration-thickness:2px;text-underline-offset:4px}
.yolalt{margin:10px 0 0;font-size:12px;color:var(--sol)}
.dosyalar{list-style:none;margin:0 0 4px;padding:0;max-width:680px}
.dosyalar li{display:flex;gap:10px;align-items:baseline;padding:8px 0;border-top:1px solid var(--c1)}
.dosyalar b{font-size:14px;font-weight:600;overflow-wrap:anywhere}
.dosyalar small{display:block;font-size:12px;color:var(--sol)}
/* yeni video formu */
.form{max-width:640px;display:flex;flex-direction:column;gap:20px}
.fb{margin:0;font-size:28px;line-height:1.1;font-stretch:112%}
.fa{margin:6px 0 0;font-size:14px;color:var(--ink2)}
.alan label,.alan .lb2{display:block;margin-bottom:8px;font-size:13px;font-weight:600}
.alan input,.alan textarea{display:block;width:100%;margin:0;padding:0 12px;border:1px solid var(--c3);border-radius:6px;background:var(--yuz);color:var(--ink);font:inherit;font-size:14px}
.alan input{height:40px}
.alan textarea{min-height:84px;padding:10px 12px;resize:vertical;line-height:1.5}
.alan input::placeholder,.alan textarea::placeholder{color:var(--sis)}
.alan small{display:block;margin-top:8px;font-size:12px;line-height:1.45;color:var(--sol)}
.alan>div:not(.secim){margin-top:8px}
.secim{display:flex;gap:6px;flex-wrap:wrap}
.secim .d2[aria-pressed=true]{border-color:var(--ink);background:var(--sec);color:var(--ink)}
.fdosya{display:flex;align-items:center;gap:10px;font-size:13px;color:var(--ink2)}
.fdug{display:flex;gap:8px;flex-wrap:wrap}
/* tarz */
.tust{flex:none;margin-bottom:18px}
.tust h2{margin:0;font-size:22px;line-height:1.2;font-stretch:108%}
.tust p{margin:4px 0 0;font-size:13px;color:var(--sol)}
.tarzlar{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:16px;align-items:start}
.tz{display:flex;flex-direction:column;gap:8px;padding:10px 10px 12px;border:1px solid var(--c1);border-radius:10px;background:var(--yuz)}
.tz.on{border-color:var(--ink2);box-shadow:inset 0 0 0 1px var(--ink2)}
.tzv{position:relative;aspect-ratio:9/16;width:100%;max-height:48vh;margin:0 auto 4px;border-radius:6px;overflow:hidden;background:#000}
.tzv video{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
.tzo{position:absolute;inset:0;width:100%;height:100%;padding:0;border:0;background:transparent;display:grid;place-items:center;color:var(--bg)}
.tzo svg{width:44px;height:44px;padding:15px 13px 15px 17px;border-radius:50%;background:rgba(249,249,249,.9)}
.tzv.cal .tzo svg{opacity:0}
.tzb{display:flex;align-items:center;gap:8px;flex-wrap:wrap}
.tzb b{font-size:14px}
.tz p{margin:0;font-size:12px;line-height:1.45;color:var(--ink2)}
.tz small{font-size:12px;color:var(--sol)}
.tz small.bek2{color:var(--kir)}
.tsag{display:flex;flex-direction:column;gap:6px;align-items:flex-start;margin:0;font-size:14px}
.tsag p{margin:0;font-size:13px;line-height:1.45;color:var(--ink2)}
.tsag2{margin:10px 0 0;font-size:13px;color:var(--sol)}.tsag2 b{color:var(--ink)}
/* hızlı seçim */
.hsb{margin-left:auto}
.hs{flex:1;min-height:0;overflow:auto;padding:18px 8px 0 0;max-width:720px}
.hsust{display:flex;align-items:baseline;justify-content:space-between;gap:12px}
.hsust h3{margin:0;font-size:22px;line-height:1.2;font-stretch:108%}
.hsust span{font-size:13px;color:var(--sol);font-variant-numeric:tabular-nums;white-space:nowrap}
.hsyer{margin:4px 0 16px;font-size:13px;color:var(--sol)}
.hsop{display:grid;grid-template-columns:30px minmax(0,1fr) auto;gap:12px;align-items:center;width:100%;margin-bottom:8px;padding:12px;border:1px solid var(--c2);border-radius:8px;background:transparent;text-align:left}
.hsop kbd{display:grid;place-items:center;width:30px;height:30px;border-radius:6px;background:var(--sec);box-shadow:inset 0 0 0 1px var(--c3);font:600 14px Archivo,sans-serif}
.hsop.calan{border-color:var(--ink2)}.hsop.calan kbd{background:var(--ink);color:var(--bg)}
.hsop.secili{border-color:var(--kir);background:var(--kirK)}
.hsalt{display:flex;gap:8px;flex-wrap:wrap;margin-top:8px}
.hsipucu{margin:12px 0 0;font-size:12px;color:var(--sol)}
.hsbos h3{margin:0;font-size:20px}
.gizli{display:none!important}"""
rep(".gizli{display:none!important}", CSS)

rep(".onay{margin-top:8px}\n}",
    ".onay{margin-top:8px}\n.lg{display:none}.yenib{width:auto;margin:0}\n.tarzlar{grid-template-columns:repeat(auto-fit,minmax(200px,1fr))}.tzv{max-height:none}\n}")
rep(".akis .l{font-size:10px}.kozet b{font-size:32px}}",
    ".akis .l{font-size:10px}.kozet b{font-size:32px}.kutub .uzun{display:none}.kutub .kisa{display:inline}.kutub{padding-left:10px;gap:6px}.kim.genis{grid-template-columns:1fr;gap:2px 0}.kim.genis dd{margin-bottom:8px}}\n@media (max-width:420px){.kutub .kisa{display:none}.kutub{padding-left:5px}}")

# HTML
rep('<button data-ekran="marka">Marka</button></nav></header>',
    '<button data-ekran="marka">Marka</button></nav><button class="kutub" id="kutuBtn" aria-expanded="false" aria-controls="kpop"><span class="uzun">Claude\'a gidecek</span><span class="kisa">Claude</span><span class="say" id="kutuSay"></span><span class="soru gizli" id="kutuSoru"></span></button></header>\n'
    '<div class="kpop gizli" id="kpop" role="dialog" aria-label="Claude\'a gidecekler"></div>')
rep('<div class="sgruplar" id="sGruplar"></div>\n</div>',
    '<div class="sgruplar" id="sGruplar"></div>\n<div class="hs gizli" id="sHizli" aria-live="polite"></div>\n</div>\n'
    '<div class="gor buyu gizli" id="gTarz"></div>\n<div class="gor buyu gizli" id="gBilgi"></div>\n<div class="gor buyu gizli" id="gHam"></div>')
rep('<div id="sHarita" class="gizli"></div>',
    '<div id="sHarita" class="gizli"></div>\n<div id="sTarz" class="gizli"></div>\n<div id="sBilgi" class="gizli"></div>')
rep('<div class="ust"><span class="chip" id="notTc">0:00</span><span style="margin-left:auto"></span>',
    '<div class="ust"><span class="cps" role="group" aria-label="Not nereye"><button class="cp" id="notTc" aria-pressed="true" aria-label="Notu bu ana bağla">0:00</button><button class="cp" id="notGenel" aria-pressed="false">Genel</button></span><span style="margin-left:auto"></span>')
rep('<input type="file" id="refDosya" class="gizli" accept="image/*,video/*">',
    '<input type="file" id="refDosya" class="gizli" accept="image/*,video/*">\n<input type="file" id="hamDosya" class="gizli">')

open(P, 'w', encoding='utf-8').write(s)
print('css/html tamam', len(s))
