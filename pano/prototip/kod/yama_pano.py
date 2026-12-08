"""Panonun ana ekranı ve aşama sayfaları (23 Kas; Murathan: "ContentOS e basınca bir dashboard olsun. Orada videoların
durumlarını göreyim. yukarıdan aşağıya doğru akışlar olsun. Solda aşamalar olsun" ve "her bir aşamanın içini o adıma göre
özelleştirmek lazım aynı inceleme sayfasının içi gibi"; düğüme basınca "Videonun o aşaması"; tasarım önizlemesine "tamam").
1) Ana ekran (#pano, logo açar; açılışta bu): solda aşamalar satır satır, her uzun video ve her short bir sütun, akış
   yukarıdan aşağı; düğüm bitti / sende / Claude'da / sırada; üstte "Sende N iş", sayılar ve Sıradaki. Shortun durakları
   uzun videonun satırlarında (Kesit Kesim'in, Tarz Harita'nın, Pilot Önizleme'nin, Short Video'nun); kesit adayları tek sütun.
   Sütunun başlığı videonun ekranını, düğüm o aşamayı açar. Dar ekranda video başına dikey liste.
2) Aşama sayfası (İnceleme'nin ekranı yeni iskelette): üstte Pano › video › aşama; solda videonun kartı ve dikey aşama
   listesi; ortada aşamanın başlığı, durumu ve tek cümlelik açıklaması, altında aşamanın mevcut ekranı; sağda o aşamada
   yapılacak iş (ana düğme) ve Claude'a not. Alttaki eski ray kalktı.
3) Gelinmemiş aşama kendi boş halini gösterir: Claude ne yapacak, senden istenecek, kilit; Ses'te müzik yerleri (bölüm
   başları) ve kanalın ses sözlüğü; sağda "Ne zaman açılır" ve o aşamaya giden yol.
Sayılar ve durumlar gömülü veriden ve veritabanından; uydurma yok.
Sıra: ... yama_shgrup.py, yama_akis.py, bu dosya, sonra kur.py.
"""
import os
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
s = open('sablon.html', encoding='utf-8').read()

def rep(a, b):
    global s
    assert s.count(a) == 1, (s.count(a), a[:90])
    s = s.replace(a, b)

def fonk(bas, yeni):   # bas ile başlayan fonksiyonu (ilk "\n}\n"ye kadar) değiştirir
    global s
    assert s.count(bas) == 1, (s.count(bas), bas)
    i = s.index(bas); j = s.index('\n}\n', i) + 3
    s = s[:i] + yeni + '\n' + s[j:]

# ---------- CSS ----------
rep('</style>\n</head>', r'''/* ana ekran ve aşama sayfaları (23 Kas) */
.bar .logo{height:100%;padding:0 2px;border:0;border-bottom:2px solid transparent;background:none;color:var(--ink);cursor:pointer;font-family:inherit}
.bar .logo[aria-current=page]{border-bottom-color:var(--kirD)}
.bar .logo:focus-visible{outline:2px solid var(--ink);outline-offset:2px}
#ek-pano{overflow-x:clip}
.sek button{flex:none}
@media (max-width:600px){.bar .logo{display:inline-flex;align-items:center;flex:none;padding:0 6px;font-size:0;letter-spacing:0}.bar .logo i{font-size:15px;margin:0}}
.pano-sf{max-width:1440px;margin:0 auto;padding:28px 32px 56px;display:flex;flex-direction:column;gap:22px}
.pn-bas{display:flex;flex-wrap:wrap;align-items:flex-end;gap:16px 24px}
.pn-baslik{display:flex;flex-direction:column;gap:6px;flex:1 1 420px}
.pn-baslik h1{margin:0;color:var(--ink);font-size:30px;font-weight:800;letter-spacing:-.01em;line-height:1.15}
.pn-baslik p{margin:0;font-size:14px;color:var(--sol)}
.pn-ozet{display:flex;flex-wrap:wrap;align-items:center;gap:8px}
.pn-cip{display:inline-flex;align-items:center;height:28px;padding:0 12px;border-radius:14px;background:var(--yuz2);color:var(--ink2);font-size:13px;font-weight:500;white-space:nowrap}
.pn-cip.kir{background:var(--kirD);color:#fff;font-weight:700}
.pn-sira,.pn-yeni{display:inline-flex;align-items:center;gap:8px;height:36px;padding:0 14px;border:1px solid var(--ink2);border-radius:18px;background:none;color:var(--ink);font-size:13px;font-weight:600;white-space:nowrap;cursor:pointer}
.pn-sira:hover,.pn-yeni:hover{background:var(--c1)}
.pn-yeni{border-color:var(--c3);color:var(--ink2)}
.pn-kutu{overflow-x:auto;border:1px solid var(--c1);border-radius:12px;background:rgba(13,12,10,.72)}
.pn-iz{display:grid}
.pn-grp{padding:14px 14px 0;font-size:12px;font-weight:600;color:var(--sol)}
.pn-grp span{font-weight:400}
.pn-grp.as{padding-left:18px}
.pn-ayr{background:linear-gradient(var(--c3),var(--c3)) center/1px 100% no-repeat}
.pn-kir{display:flex;align-items:flex-end;padding:0 18px 30px;font-size:12px;color:var(--sol);line-height:1.4}
.pn-uz,.pn-ks{position:relative;display:flex;flex-direction:column;gap:4px;padding:14px 14px 26px;border:0;background:none;color:inherit;font:inherit;text-align:left;cursor:pointer}
.pn-uz .k{width:100%;aspect-ratio:16/9;margin-bottom:6px;border:1px solid var(--c1);border-radius:8px;background:var(--yuz2) center/cover no-repeat}
.pn-uz b{font-size:15px;font-weight:700;color:var(--ink)}
.pn-uz small{font-size:12px;color:var(--sol)}
.pn-uz small em,.pn-ks small.kir{font-style:normal;color:var(--kir);font-weight:600}
.pn-uz:hover b,.pn-ks:hover b{text-decoration:underline;text-underline-offset:3px}
.pn-uz::after,.pn-ks::after{content:'';position:absolute;left:50%;bottom:0;height:14px;width:2px;margin-left:-1px;background:var(--sol)}
.pn-ks.ad::after{background:repeating-linear-gradient(to bottom,var(--c2) 0 4px,transparent 4px 8px)}
.pn-ks{align-items:center;gap:3px;padding:14px 4px 26px;text-align:center}
.pn-ks .k{width:52px;height:92px;border:1px solid var(--c1);border-radius:6px;background:var(--yuz2) center/cover no-repeat}
.pn-ks .k.ad{border:1px dashed var(--c4);background:none;display:flex;flex-direction:column;align-items:center;justify-content:center;color:var(--ink2)}
.pn-ks .k.ad strong{font-size:20px;font-weight:800;line-height:1}
.pn-ks .k.ad span{font-size:10px;color:var(--sol)}
.pn-ks b{margin-top:5px;font-size:12px;font-weight:700;color:var(--ink);white-space:nowrap}
.pn-ks small{font-size:11px;font-weight:600;color:var(--sol);white-space:nowrap}
.pn-as{display:flex;align-items:center;gap:10px;height:88px;padding:0 14px 0 18px;border-top:1px solid #1A1816}
.pn-as .n{width:22px;height:22px;border:1px solid var(--c3);border-radius:50%;color:var(--sol);font-size:11px;font-weight:700;display:grid;place-items:center;flex:none}
.pn-as .ad{display:flex;flex-direction:column;gap:1px}
.pn-as b{font-size:15px;font-weight:700}
.pn-as small{font-size:12px;color:var(--sol)}
.pn-as .say{margin-left:auto;min-width:22px;height:22px;padding:0 7px;border-radius:11px;background:var(--kirD);color:#fff;font-size:12px;font-weight:700;display:grid;place-items:center;flex:none}
.pn-h{--lu:var(--c2);--la:var(--c2);position:relative;height:88px;border-top:1px solid #1A1816;display:flex;align-items:center;justify-content:center}
.pn-h::before,.pn-h::after{content:'';position:absolute;left:50%;width:2px;margin-left:-1px}
.pn-h::before{top:0;height:50%;background:var(--lu)}
.pn-h::after{top:50%;bottom:0;background:var(--la)}
.pn-h.ua{--lu:var(--sol)}.pn-h.aa{--la:var(--sol)}
.pn-h.kesik::before{background:repeating-linear-gradient(to bottom,var(--lu) 0 4px,transparent 4px 8px)}
.pn-h.kesik::after{background:repeating-linear-gradient(to bottom,var(--la) 0 4px,transparent 4px 8px)}
.pn-h.son::after,.pn-h.bos::before,.pn-h.bos::after{display:none}
.pn-h .ok{position:absolute;left:50%;top:9px;margin-left:-5px;color:var(--lu)}
.pn-d{position:relative;z-index:1;width:44px;height:44px;padding:0;border:0;border-radius:50%;background:none;display:grid;place-items:center;cursor:pointer}
.pn-d i{display:grid;place-items:center;border-radius:50%}
.pn-d.b i{width:24px;height:24px;background:var(--ink2)}
.pn-d.c i{width:16px;height:16px;border:2px solid var(--ink2);background:var(--yuz)}
.pn-d.c i::after{content:'';width:6px;height:6px;border-radius:50%;background:var(--ink2)}
.pn-d.r i{width:14px;height:14px;border:2px solid var(--c4);background:var(--yuz)}
.pn-d:hover i{box-shadow:0 0 0 3px var(--c2)}
.pn-p{position:relative;z-index:1;display:inline-block;max-width:94%;padding:5px 11px;border:0;border-radius:999px;background:var(--kirD);color:#fff;font-family:inherit;font-size:12px;font-weight:700;line-height:1.3;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;box-shadow:0 0 0 4px rgba(224,5,0,.2);cursor:pointer}
.pn-p:hover{background:#F2160F}
.pn-p.sira{box-shadow:0 0 0 2px var(--yuz),0 0 0 4px var(--ink)}
.pn-p.gri{background:var(--c2);color:var(--ink2);box-shadow:none}
.pn-sirae{position:absolute;top:14px;left:50%;transform:translateX(-50%);font-size:10px;font-weight:700;letter-spacing:.08em;color:var(--ink);white-space:nowrap}
.pn-d:focus-visible,.pn-p:focus-visible,.pn-uz:focus-visible,.pn-ks:focus-visible,.pn-sira:focus-visible,.pn-yeni:focus-visible{outline:2px solid var(--ink);outline-offset:2px}
.pn-lej{display:flex;flex-wrap:wrap;align-items:center;gap:10px 22px;font-size:12px;color:var(--sol)}
.pn-lej>span{display:inline-flex;align-items:center;gap:8px}
.pn-lej>span>i{flex:none}
.pn-lej .lj-bek{width:26px;height:14px;border-radius:7px;background:var(--kirD)}
.pn-lej .lj-bit{width:16px;height:16px;border-radius:50%;background:var(--ink2);display:grid;place-items:center}
.pn-lej .lj-cl{width:16px;height:16px;border:2px solid var(--ink2);border-radius:50%;display:grid;place-items:center}
.pn-lej .lj-cl::after{content:'';width:6px;height:6px;border-radius:50%;background:var(--ink2)}
.pn-lej .lj-sr{width:14px;height:14px;border:2px solid var(--c4);border-radius:50%}
.pn-lej .lj-yk{width:2px;height:16px;background:repeating-linear-gradient(to bottom,var(--sol) 0 4px,transparent 4px 8px)}
.pn-lej .lj-ip{margin-left:auto}
.pn-bos{padding:40px 24px;color:var(--sol);font-size:14px}
.pn-mob{display:none;flex-direction:column;gap:14px}
.pn-mv{border:1px solid var(--c1);border-radius:12px;background:var(--yuz);padding:14px}
.pn-mvb{display:flex;align-items:center;gap:12px;width:100%;padding:0;border:0;background:none;color:inherit;font:inherit;text-align:left;cursor:pointer}
.pn-mvb .k{width:84px;aspect-ratio:16/9;flex:none;border-radius:6px;background:var(--yuz2) center/cover no-repeat}
.pn-mvb b{display:block;font-size:15px}
.pn-mvb small{font-size:12px;color:var(--sol)}.pn-mvb small em{font-style:normal;color:var(--kir);font-weight:600}
.pn-ml{list-style:none;margin:12px 0 0;padding:0;display:flex;flex-direction:column;gap:2px}
.pn-ml button{display:flex;align-items:center;gap:12px;width:100%;min-height:40px;padding:6px 8px;border:0;border-radius:8px;background:none;color:var(--ink2);font:inherit;font-size:14px;text-align:left;cursor:pointer}
.pn-ml button:hover{background:var(--yuz2)}
.pn-ml i{width:14px;height:14px;flex:none;border-radius:50%;border:2px solid var(--c4)}
.pn-ml .gecti i,.pn-ml .onay i{border-color:var(--ink2);background:var(--ink2)}
.pn-ml .simdi i{border-color:var(--ink2);box-shadow:inset 0 0 0 3px var(--yuz),inset 0 0 0 7px var(--ink2)}
.pn-ml .sende i{border-color:var(--kirD);background:var(--kirD)}
.pn-ml small{margin-left:auto;font-size:12px;color:var(--sol);white-space:nowrap}
.pn-ml .sende small{color:var(--kir);font-weight:600}
.pn-ml .shs{padding-left:22px}
@media (max-width:700px){.pano-sf{padding:18px 14px 40px;gap:16px}.pn-baslik h1{font-size:26px}.pn-kutu,.pn-lej{display:none}.pn-mob{display:flex}}
#ek-inceleme.asm{grid-template-columns:264px minmax(0,1fr) 340px}
#ek-inceleme.asm.genis{grid-template-columns:264px minmax(0,1fr)}
#ek-inceleme.asm .liste{padding:24px 18px;gap:0}
#ek-inceleme.asm #akis,#ek-inceleme.asm #sagBas,#ek-inceleme.asm #sTarz{display:none!important}
#ek-inceleme.asm .sag{gap:14px}
#ek-inceleme.asm #asmIs{order:-2}
#ek-inceleme.asm #notKutu{order:-1;padding:16px;border:1px solid var(--c2);border-radius:12px;background:var(--yuz2)}
#ek-inceleme.asm #notKutu .kutu{background:var(--bg)}
.asol-kart{display:flex;flex-direction:column;gap:4px;width:100%;padding:0;border:0;background:none;color:inherit;font:inherit;text-align:left;cursor:pointer}
.asol-kart .k{width:100%;aspect-ratio:16/9;margin-bottom:10px;border:1px solid var(--c1);border-radius:10px;background:var(--yuz2) center/cover no-repeat}
.asol-kart b{font-size:17px;font-weight:700;color:var(--ink)}
.asol-kart small{font-size:12px;color:var(--sol)}
.asol-kart small em{font-style:normal;color:var(--kir);font-weight:600}
.asol-kart[aria-current=true] .k{outline:2px solid var(--ink);outline-offset:2px}
button.asol-kart:hover b{text-decoration:underline;text-underline-offset:3px}
.asol-kart:focus-visible{outline:2px solid var(--ink);outline-offset:4px;border-radius:10px}
.asol-kart.dikey{flex-direction:row;align-items:flex-start;gap:12px}
.asol-kart.dikey .k{width:66px;flex:none;aspect-ratio:9/16;margin:0;border-radius:8px}
.asol-kart .y{display:flex;flex-direction:column;gap:4px}
.asol-kart .y span{font-size:13px;line-height:1.4;color:var(--ink2)}
.asol-kart.dikey b{font-size:15px}
.asol-yol{list-style:none;margin:18px 0 0;padding:0}
.asol-yol li{position:relative}
.asol-yol li::before{content:'';position:absolute;left:22px;top:0;bottom:0;width:2px;margin-left:-1px;background:var(--c2)}
.asol-yol li:first-child::before{top:50%}.asol-yol li:last-child::before{bottom:50%}
.asol-yol li.gecti::before,.asol-yol li.onay::before{background:var(--sol)}
.asol-yol button{position:relative;display:flex;align-items:center;gap:14px;width:100%;min-height:60px;padding:8px 10px 8px 12px;border:0;border-radius:10px;background:none;color:inherit;font:inherit;text-align:left;cursor:pointer}
.asol-yol button:hover{background:var(--yuz2)}
.asol-yol button:disabled{cursor:default;background:none}
.asol-yol li.bu button{background:var(--sec)}
.asol-yol button:focus-visible{outline:2px solid var(--ink);outline-offset:-2px}
.asol-yol i{position:relative;z-index:1;flex:none;width:20px;height:20px;border-radius:50%;display:grid;place-items:center}
.asol-yol .gecti i,.asol-yol .onay i{background:var(--ink2)}
.asol-yol .sende i{background:var(--kirD);box-shadow:0 0 0 4px rgba(224,5,0,.25)}
.asol-yol .sende i::after{content:'';width:6px;height:6px;border-radius:50%;background:#fff}
.asol-yol .simdi i{border:2px solid var(--ink2);background:var(--yuz)}
.asol-yol .simdi i::after{content:'';width:6px;height:6px;border-radius:50%;background:var(--ink2)}
.asol-yol .sirada i{width:16px;height:16px;margin:0 2px;border:2px solid var(--c4);background:var(--yuz)}
.asol-yol b{display:block;font-size:14px;font-weight:600;color:var(--ink)}
.asol-yol small{display:block;font-size:12px;color:var(--sol)}
.asol-yol .sende small{color:var(--kir);font-weight:600}
.asm-bas{flex:none;margin:0 0 18px}
.asm-bas .s1{display:flex;align-items:center;gap:12px;flex-wrap:wrap}
.asm-bas h1{margin:0;font-size:30px;font-weight:800;letter-spacing:-.01em;line-height:1.15}
.asm-dur{display:inline-flex;align-items:center;height:24px;padding:0 10px;border-radius:12px;background:var(--c2);color:var(--ink2);font-size:12px;font-weight:700}
.asm-dur.sende{background:var(--kirD);color:#fff}
.asm-bas p{margin:8px 0 0;max-width:760px;font-size:14px;color:var(--sol)}
.asm-is{padding:18px;border:1px solid var(--c2);border-radius:12px;background:var(--yuz2);display:flex;flex-direction:column;gap:4px}
.asm-et{margin:0 0 4px;font-size:12px;font-weight:600;color:var(--sol)}
.asm-is .bas{font-size:20px;font-weight:700;line-height:1.25;color:var(--ink)}
.asm-is .bas.buyuk{font-size:42px;font-weight:800;letter-spacing:-.02em;line-height:1.05;font-variant-numeric:tabular-nums}
.asm-is .alt{font-size:13px;color:var(--sol)}
.asm-is .acik{margin:8px 0 0;font-size:12.5px;line-height:1.5;color:var(--sol)}
.asm-dug{display:flex;flex-direction:column;gap:8px}
.asm-dug:empty{display:none}
#asmIs .onay{margin-top:12px}
#asmIs .asm-git{margin-top:12px;width:fit-content}
.asm-zin{list-style:none;margin:10px 0 0;padding:0;display:flex;flex-direction:column;gap:10px}
.asm-zin li{display:flex;align-items:flex-start;gap:12px}
.asm-zin i{flex:none;width:18px;height:18px;margin-top:2px;border-radius:50%;border:2px solid var(--c4);display:grid;place-items:center}
.asm-zin .sende i{border:0;background:var(--kirD);box-shadow:0 0 0 4px rgba(224,5,0,.25)}
.asm-zin .sende i::after{content:'';width:6px;height:6px;border-radius:50%;background:#fff}
.asm-zin .simdi i::after{content:'';width:6px;height:6px;border-radius:50%;background:var(--ink2)}
.asm-zin .simdi i{border-color:var(--ink2)}
.asm-zin b{display:block;font-size:14px;font-weight:600;color:var(--ink)}
.asm-zin small{display:block;font-size:12px;color:var(--sol)}
.asm-zin .sende small{color:var(--kir)}
.bosh{display:flex;flex-direction:column;gap:16px;max-width:860px}
.bosh .blok{padding:18px;border:1px solid var(--c1);border-radius:12px;background:var(--yuz)}
.bosh .blok h3{margin:0 0 12px;font-size:15px;font-weight:700}
.bosh .blok h3 span{font-weight:400;color:var(--sol)}
.bosh .izg{display:grid;grid-template-columns:repeat(auto-fill,minmax(200px,1fr));gap:10px}
.bosh .yer{padding:12px 14px;border:1px dashed var(--c3);border-radius:8px}
.bosh .yer b{display:block;font-size:14px}
.bosh .yer small{display:block;margin-top:6px;font-size:12px;color:var(--sol)}
.bosh .dip{margin:12px 0 0;font-size:12px;color:var(--sol)}
.bosh .cipler{display:flex;flex-wrap:wrap;gap:8px}
.bosh .cipler span{display:inline-flex;align-items:center;min-height:32px;padding:4px 12px;border:1px solid var(--c2);border-radius:16px;font-size:13px;color:var(--ink2)}
.bosh .c{margin:0;font-size:14px;line-height:1.55;color:var(--ink2)}
.bosh .yap{list-style:none;margin:0;padding:0;display:flex;flex-direction:column;gap:10px}
.bosh .yap li{display:flex;align-items:center;gap:12px;font-size:14px;color:var(--ink2)}
.bosh .yap li::before{content:'';flex:none;width:18px;height:18px;border:1.5px solid var(--c4);border-radius:4px}
.bosh .yap.bitti li::before{border-color:var(--ink2);background:var(--ink2) url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 12 12'%3E%3Cpath d='M2.5 6.3l2.3 2.3 4.7-5' fill='none' stroke='%23111' stroke-width='1.9' stroke-linecap='round' stroke-linejoin='round'/%3E%3C/svg%3E") center/12px no-repeat}
.bosh .kilit{margin:0;font-size:12.5px;color:var(--sol)}
@media (max-width:900px){#ek-inceleme.asm,#ek-inceleme.asm.genis{grid-template-columns:minmax(0,1fr)}#ek-inceleme.asm .liste{flex-direction:column;padding:14px 16px;gap:0}.asol-kart,.asol-kart.dikey{display:grid;grid-template-columns:96px minmax(0,1fr);column-gap:12px;row-gap:2px;align-items:center}.asol-kart .k{grid-row:span 2;width:96px;margin:0}.asol-kart.dikey{grid-template-columns:40px minmax(0,1fr)}.asol-kart.dikey .k{width:40px}.asol-yol li{flex:none}.asol-kart .y span{display:none}.asol-yol{display:flex;gap:6px;margin:12px 0 0;overflow-x:auto;scrollbar-width:none}.asol-yol::-webkit-scrollbar{display:none}.asol-yol li::before{display:none}.asol-yol button{min-height:0;gap:8px;padding:6px 12px 6px 8px;border:1px solid var(--c2);border-radius:18px;white-space:nowrap}.asol-yol small{display:none}.asol-yol li.sende button{border-color:var(--kirD)}.asol-yol i{width:14px;height:14px}.asol-yol .sirada i{width:12px;height:12px;margin:0 1px}.asm-bas h1{font-size:24px}}
</style>
</head>''')

# ---------- HTML ----------
rep('<span class="logo" role="img" aria-label="ContentOS">CONTENT<i aria-hidden="true"></i>S</span>',
    '<button class="logo" id="logoBtn" aria-label="ContentOS: pano">CONTENT<i aria-hidden="true"></i>S</button>')
rep('<div class="app ekran gizli" id="ek-inceleme">',
    '<section class="ekran gizli" id="ek-pano" aria-label="Pano"><div class="pano-sf" id="pnSayfa"></div></section>\n<div class="app ekran gizli asm" id="ek-inceleme">')
rep('<nav class="kirinti gizli" id="kirinti" aria-label="Konum"></nav>',
    '<nav class="kirinti gizli" id="kirinti" aria-label="Konum"></nav>\n<div class="asm-bas gizli" id="asamaBas"></div>')
rep('<div><div class="bas2"><h2 id="durak"></h2>',
    '<section class="asm-is gizli" id="asmIs" aria-label="Bu aşamada yapılacak iş"><p class="asm-et" id="asmEt"></p><div id="asmIc"></div><div class="asm-dug" id="asmDug"><button class="d2 asm-git gizli" id="asmGit"></button></div><div id="asmIc2"></div></section>\n<div id="sagBas"><div class="bas2"><h2 id="durak"></h2>')
rep('<div id="notKutu">\n<div class="kutu">', '<div id="notKutu">\n<p class="asm-et">Claude\'a not</p>\n<div class="kutu">')

# ---------- JS: ekranlar ve yönlendirme ----------
rep("const EKRANLAR = ['inceleme', 'shorts', 'short', 'marka', 'takvim', 'playground'];",
    "const EKRANLAR = ['pano', 'inceleme', 'shorts', 'short', 'marka', 'takvim', 'playground'];")
rep("if (!EKRANLAR.includes(ad)) ad = 'inceleme';", "if (!EKRANLAR.includes(ad)) ad = 'pano';")
rep("$$('.sek button').forEach(b => { if (b.dataset.ekran === sk) b.setAttribute('aria-current', 'page'); else b.removeAttribute('aria-current'); });",
    "$$('.sek button').forEach(b => { if (b.dataset.ekran === sk) b.setAttribute('aria-current', 'page'); else b.removeAttribute('aria-current'); });\n"
    "  { const lb = $('#logoBtn'); if (lb) { if (ad === 'pano') lb.setAttribute('aria-current', 'page'); else lb.removeAttribute('aria-current'); } }")
rep("if (ad === 'shorts') shCiz(); else if (!shv.paused) shv.pause();",
    "if (ad === 'shorts') shCiz(); else if (!shv.paused) shv.pause();\n  if (ad === 'pano') pnCiz();")
rep("if (gr === 'inceleme') { liste(); kirintiCiz(); ciz(); if (G && G.tip === 'pipeline') pipeCiz(); }",
    "if (gr === 'inceleme' && secBekle && cur) { sec(cur, gor); return; }\n"
    "  if (gr === 'inceleme') { liste(); kirintiCiz(); ciz(); if (G && G.tip === 'pipeline') pipeCiz(); asmCiz(); }")
rep("if (cur && ekr !== 'marka' && ekr !== 'takvim' && ekr !== 'playground')",
    "if (cur && ekr !== 'marka' && ekr !== 'takvim' && ekr !== 'playground' && ekr !== 'pano' && ekr !== '')")
rep("function sec(x, durak) {\n  if (!x) return;", "function sec(x, durak) {\n  if (!x) return;\n  secBekle = false;")

# arka plandaki yenileme İnceleme gizliyken sayfayı değiştirmez; İnceleme açılınca seçim yeniden kurulur
fonk('function videolariYenile() {', r'''function videolariYenile() {
  const tas = veri.yeni.filter(y => !VIDEOS_DB.some(x => x.id === y.id)).sort((a, b) => String(a.zaman || '').localeCompare(String(b.zaman || ''))).map(taslak);
  VIDEOS = VIDEOS_DB.concat(tas);
  pnYenile();
  if (!cur || cur.yerel) { liste(); return; }
  const y = vbul(cur.id);
  if (!y) { if (incGizli()) { cur = VIDEOS[0]; G = durakG(cur, durakSira(cur).some(([d]) => d === gor) ? gor : 'pipeline'); secBekle = true; return; } sec(VIDEOS[0]); return; }
  const eskiSrc = G ? G.src : null, eskiTip = G ? G.tip : null;
  cur = y; G = durakG(y, gor);
  if (G.tip !== eskiTip || (G.tip === 'oynatici' && G.src !== eskiSrc)) { if (incGizli()) { secBekle = true; return; } sec(y, gor); return; }
  baslikYaz(); liste(); akis(); eksik(); onay();
  if (G.tip === 'tarz') tarzCiz(); else gorunumYenile();
}''')

rep("  kutuCiz(); siraSay();\n}", "  kutuCiz(); siraSay(); pnYenile(); if (!incGizli()) asmCiz();\n}")
rep("if (!G || !G.onay) { b.classList.add('gizli'); return; }", "if (!G || !G.onay) { b.classList.add('gizli'); asmCiz(); return; }")
rep("  b.setAttribute('aria-pressed', !!o); b.textContent = o ? 'Onaylandı, geri al' : ad;\n}",
    "  b.setAttribute('aria-pressed', !!o); b.textContent = o ? 'Onaylandı, geri al' : (G.tip === 'oynatici' ? onayAd(cur, gor) : G.tip === 'kesim' ? 'Kesimi onayla' : ad);\n  asmCiz();\n}")
rep("  }).join('');\n  kesCalDurum();\n}", "  }).join('');\n  kesCalDurum();\n  asmIsCiz();\n}")
rep("`/ ${S.turler.length} tür seçildi`;\n  kesCalDurum();\n}", "`/ ${S.turler.length} tür seçildi`;\n  kesCalDurum();\n  asmIsCiz();\n}")
rep(" : 'Seçmezsen önerimle onaylanır.'}</p>`;\n}\n", " : 'Seçmezsen önerimle onaylanır.'}</p>`;\n  asmIsCiz();\n}\n")

# ---------- JS: sol sütun, konum satırı, boş hal ----------
fonk('function liste() {', r'''function liste() { asmSol(); }''')

fonk('function kirintiCiz() {', r'''function kirintiCiz() {
  const el = $('#kirinti');
  if (!G || !cur) { el.classList.add('gizli'); return; }
  const ok = '<span aria-hidden="true">›</span>', p = ['<button data-pnpano="1">Pano</button>'];
  if (cur.yerel) { p.push('<b>Yeni video</b>'); el.innerHTML = p.join(ok); el.classList.remove('gizli'); return; }
  const ana = cur.ana ? vbul(cur.ana) : null, ben = cur.ana ? 'Short ' + (cur.no || '') : cur.ad;
  if (ana) p.push(`<button data-genel="${esc(ana.id)}">${esc(ana.ad)}</button>`);
  if (G.tip === 'pipeline') p.push(`<b>${esc(ben)}</b>`);
  else {
    p.push(cur.ana ? `<button data-shov="1">${esc(ben)}</button>` : `<button data-genel="${esc(cur.id)}">${esc(ben)}</button>`);
    if (gor === 'kesitler') p.push('<b>Yeni kesit</b>');
    else if (G.tip === 'kareler' && ked) p.push('<button data-karegeri="1">Kareler</button>', `<b>${esc(ked.o.ad)}</b>`);
    else p.push(`<b>${esc(DAD[gor] || gor)}</b>`);
  }
  el.innerHTML = p.join(ok); el.classList.remove('gizli');
}''')

fonk('function bilgiCiz() {', r'''function bilgiCiz() {
  const x = cur, d = gor, st = durakDurum(x, d), b = bilgi(x, d), blok = (h, ic) => `<section class="blok"><h3>${h}</h3>${ic}</section>`;
  const yap = (l, bitti) => `<ul class="yap${bitti ? ' bitti' : ''}">${l.map(t => `<li>${esc(t)}</li>`).join('')}</ul>`;
  const kesitEk = d === 'kesit' && x.alt ? blok('Kesit', `<p class="c">«${esc(x.alt)}»${x.sure ? ', ' + esc(x.sure) : ''}${x.kaynak ? ', ' + esc(x.kaynak) + ' videosundan' : ''}</p>`) : '';
  let h = kesitEk;
  if (st === 'gecti' || st === 'onay') h += blok('Bu aşamada', `<p class="c">Claude ${esc(kucuk(b.c || ''))}</p>`) + blok('Senin işin', yap(istenecek(x, d), true));
  else {
    if (!x.dikey && d === 'ses') h += muzikBlok(x) + blok('Efektler <span>· kanalın ses sözlüğü kendiliğinden uygulanır</span>', `<div class="cipler">${SES_SOZLUK.map(t => `<span>${esc(t)}</span>`).join('')}</div>`);
    else h += blok('Claude ne yapacak', `<p class="c">Claude ${esc(kucuk(b.c || ''))}</p>`);
    h += blok('Senden istenecek', yap(istenecek(x, d), false));
    if (b.k) h += `<p class="kilit">Kilit: ${esc(b.k)}</p>`;
  }
  $('#gBilgi').innerHTML = `<div class="bosh">${h}</div>`;
}''')

# ---------- JS: ana ekran ve aşama yardımcıları ----------
rep("window.addEventListener('hashchange', () => goster(location.hash.slice(1)));", r'''window.addEventListener('hashchange', () => goster(location.hash.slice(1)));

// ---------- ana ekran ve aşama sayfaları (23 Kas) ----------
let secBekle = false;   // İnceleme gizliyken gelen değişiklik: açılınca seçim yeniden kurulur
const incGizli = () => $('#ek-inceleme').classList.contains('gizli');
const kucuk = t => { t = String(t || ''); return t.charAt(0).toLocaleLowerCase('tr') + t.slice(1); };
const SATIR_S = { kesim: 'kesit', harita: 'tarz', kareler: 'kareler', onizleme: 'pilot', video: 'short', yayin: 'yayin' };
const YONE = { ham: 'Hama', kesim: 'Kesime', harita: 'Haritaya', kareler: 'Karelere', onizleme: 'Önizlemeye', video: 'Videoya', ses: 'Sese', yayin: 'Yayına', kesit: 'Kesite', tarz: 'Tarza', pilot: 'Pilota', short: 'Shorta' };
const SES_SOZLUK = ['Tam ekrana giriş: flanger', "Berk'e dönüş: tık", 'Haber: dijital tık, hafif hava', 'Yan metin: kayma', 'Öğe belirince: yumuşak tok', 'Alt metin, zoom, kapanış: sessiz'];
const ISTENECEK = {
  ham: ['Ham çekimin yerini ver', 'Ayrı mikrofon kaydını ver (varsa)', 'Scripti ver', 'Renk ayarını kimin yaptığını söyle'],
  kesim: ['Kısaltma önerisindeki kesimleri seç', 'Kesimi onayla'],
  harita: ['Öğe türlerini tek tek onayla', 'Eksik malzemeyi (ekran kaydı, görüntü) gönder'],
  kareler: ['Duran kareye bak, editörün karesiyle karşılaştır', 'Tasarım yönünü onayla'],
  onizleme: ['Önizlemeyi izle', 'Bu ana not bırak', 'Önizlemeyi onayla'],
  video: ['Bütün videoyu izle', 'Zaman kodlu not bırak', 'Videoyu onayla'],
  ses: ['Müzik parçalarını dinleyip seç', 'Yeni öğe tiplerinin sesini seç (varsa)', 'Karışımı dinle ve onayla'],
  yayin: ["Yayın gününü Takvim'de seç", 'Videoyu yayınla', 'Yayından sonra izleyici tutma verisini bırak'],
  's.kesit': ['Kesitin başını ve sonunu ayarla'],
  's.tarz': ['Üç tarzın örneğini izle', 'Birini seç ya da önerimle onayla'],
  's.kareler': ['Sahnelere bak', 'Yazıya ve zamana not bırak', 'Kareleri onayla'],
  's.pilot': ['Pilotu izle', 'Not bırak ya da onayla'],
  's.short': ['Tam shortu izle', 'Zaman kodlu not bırak', 'Shortu onayla'],
  's.yayin': ["Yayın gününü Takvim'de seç", 'Shortu yayınla', 'Yayından sonra izleyici tutma verisini bırak'],
};
const istenecek = (x, d) => ISTENECEK[(x.dikey ? 's.' : '') + d] || ISTENECEK[d] || [bilgi(x, d).s || ''];
const BURADA = { ham: 'Claude dosyaları ölçer, kaydı açar; eksik varsa burada söyler.', kesim: 'Claude tekrarları atar; video uzunsa kısaltma önerisini burada getirir.', harita: 'Claude haritayı scriptin üstüne koyar; türleri burada onaylarsın.', kareler: 'Claude yeni öğe tiplerinin karelerini burada gösterir; yönü onaylarsın.', onizleme: 'Claude açılış dahil ilk dakikaları çizer; burada izleyip onaylarsın.', video: 'Claude bütün videoyu 1080p çizer; burada not bırakıp onaylarsın.', ses: 'Claude karışımı hazırlar; seçenekleri burada dinleyip seçersin.', yayin: "Claude 4K son sürümü ve künyeyi hazırlar; yayın günü Takvim'den.", kesit: 'Claude kesiti 9:16 keser; başını ve sonunu burada ayarlarsın.', tarz: 'Claude bir tarz önerir; üç örneği burada izleyip seçersin.', 's.kareler': 'Claude shortun sahnelerini kurar; burada not bırakırsın.', pilot: 'Claude ilk 10–20 saniyeyi sesli çizer; burada onaylarsın.', short: 'Claude tam shortu çizer; burada not bırakıp onaylarsın.', 's.yayin': "Yayın günü Takvim'den; yayından sonra tutma verisi burada." };
const burada = (x, d) => BURADA[(x.dikey ? 's.' : '') + d] || BURADA[d] || '';
// sayının okunuşuna göre belirtme eki (v17'yi, v1'i, v3'ü) ve ayrılma eki (28:23'ten, 24:40'tan)
function sayiEk(n, ayrilma) {
  n = Math.abs(Math.round(+n || 0));
  const B = ['ı', 'i', 'yi', 'ü', 'ü', 'i', 'yı', 'yi', 'i', 'u'], O = ['', 'u', 'yi', 'u', 'ı', 'yi', 'ı', 'i', 'i', 'ı'];
  const Ba = ['dan', 'den', 'den', 'ten', 'ten', 'ten', 'dan', 'den', 'den', 'dan'], Oa = ['', 'dan', 'den', 'dan', 'tan', 'den', 'tan', 'ten', 'den', 'dan'];
  if (n % 10 || n === 0) return (ayrilma ? Ba : B)[n % 10];
  if (n % 100) return (ayrilma ? Oa : O)[(n / 10 | 0) % 10];
  if (n % 1000) return ayrilma ? 'den' : 'ü';
  return ayrilma ? 'den' : 'i';
}
const zamanDan = t => { const k = kisa(t), p = k.split(':'), son = +p[p.length - 1]; return k + "'" + sayiEk(son === 0 && p.length > 1 ? +p[0] : son, true); };
// özel adın ekleri: Ajan'ın, Kendini Eğit'in; Ajan'dan, Kendini Eğit'ten
function adEk(ad, tur) {
  const l = String(ad || '').toLocaleLowerCase('tr').trim(), son = l.slice(-1), sesli = 'aeıioöuü';
  const sv = [...l].reverse().find(c => sesli.includes(c)) || 'a', kalin = 'aıou'.includes(sv);
  if (tur === 'in') { const v = 'aı'.includes(sv) ? 'ı' : 'ei'.includes(sv) ? 'i' : 'ou'.includes(sv) ? 'u' : 'ü'; return "'" + (sesli.includes(son) ? 'n' : '') + v + 'n'; }
  return "'" + ('çfhkpsşt'.includes(son) ? 't' : 'd') + (kalin ? 'an' : 'en');
}
const kisaAd = ad => { const p = String(ad || '').trim().split(/\s+/); return p.length > 1 ? p.map(w => w.charAt(0).toLocaleUpperCase('tr')).join('') : String(ad || ''); };
function onayAd(x, d) {
  const g = x.duraklar && x.duraklar[d], m = g && /^v(\d+)$/i.exec(String(g.surum || ''));
  if (d === 'onizleme') return 'Önizlemeyi onayla';
  if (d === 'video') return m ? `${g.surum}'${sayiEk(m[1])} onayla` : 'Videoyu onayla';
  if (d === 'pilot') return 'Pilotu onayla';
  if (d === 'short') return 'Shortu onayla';
  return 'Onayla';
}
// düğümdeki ve aşama listesindeki kısa iş adı
function pnEylem(x, d) {
  if (x.yerel) return 'Formu doldur';
  if (x.dikey) return d === 'tarz' && bul('tarz', x.id) ? 'Tarzı onayla' : (SDUR[d] || DAD[d] || d);   // tarz seçildiyse sıradaki iş onay
  const g = x.duraklar && x.duraklar[d], m = g && /^v(\d+)$/i.exec(String(g.surum || ''));
  return ({ ham: 'Formu tamamla', kesim: 'Kesimleri seç', harita: 'Türleri onayla', kareler: 'Kareleri incele', onizleme: 'Önizlemeyi izle', video: m ? `${g.surum}'${sayiEk(m[1])} onayla` : 'Videoyu izle', ses: 'Sesi seç', yayin: 'Yayın günü' })[d] || 'Aç';
}
function pnAday(x) {   // kesit adaylarının durumu (Shorts bölümündeki kararlar)
  const O = x.kesitOneri || []; if (!O.length) return null;
  const n = { bek: 0, onay: 0, sonra: 0 };
  O.forEach(o => { const st = shDurum(shKarar(x, o.id)); if (st === 'bekliyor') n.bek++; else if (st === 'onay') n.onay++; else if (st === 'sonra') n.sonra++; });
  return n.bek || n.onay || n.sonra ? n : null;
}
const pnAcik = () => !$('#ek-pano').classList.contains('gizli');
function pnYenile() { if (pnAcik()) pnCiz(); }
const PN_CHECK = '<svg width="12" height="12" viewBox="0 0 12 12" aria-hidden="true"><path d="M2.5 6.3l2.3 2.3 4.7-5" fill="none" stroke="#111" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"/></svg>';
const PN_OK = '<svg class="ok" width="10" height="6" viewBox="0 0 10 6" aria-hidden="true"><path d="M1 1l4 4 4-4" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/></svg>';
const pnBg = u => u ? ` style="background-image:url('${esc(u)}')"` : '';
function pnCiz() {
  const el = $('#pnSayfa'); if (!el) return;
  const uzun = VIDEOS.filter(x => !x.ana && !x.yerel), L = siraListe(), q0 = L[0] || null;
  const toplam = L.reduce((t, q) => t + (q.tur === 'kesit' ? q.n : 1), 0);
  // sütunlar: uzun videolar; sonra her uzun videonun kesit adayları ve shortları
  const kisalar = [];
  uzun.forEach(x => { const a = x.taslak ? null : pnAday(x); if (a) kisalar.push({ tur: 'aday', x, a }); shortlari(x).forEach(v => kisalar.push({ tur: 'short', x: v, ana: x })); });
  const shSay = kisalar.filter(k => k.tur === 'short').length, adayBek = kisalar.reduce((t, k) => t + (k.tur === 'aday' ? k.a.bek : 0), 0);
  const siraMi = (x, d) => !!q0 && q0.tur === 'durak' && q0.x.id === x.id && q0.d === d;
  const say = {}; DURAK_L.forEach(([d]) => { say[d] = 0; });
  // hücre: k = b bitti, s sende, c Claude'da, r sırada, y bu videoda yok, a adayların üstü, x boş
  const tur = st => st === 'sende' ? 's' : st === 'simdi' ? 'c' : st === 'sirada' ? 'r' : 'b';
  const kolon = (k, satirlar) => {   // satirlar: [{k, html}] -> hücre html'leri (çizgi renkleriyle)
    let acik = k !== 'aday';
    return satirlar.map((h, i) => {
      const son = i === satirlar.length - 1, sinif = ['pn-h'];
      if (h.k === 'x') return '<div class="pn-h bos"></div>';
      if (acik) sinif.push('ua');
      let alt = h.k === 'b' ? true : h.k === 'y' ? acik : false;
      if (h.k === 'a') { sinif.push('kesik'); alt = false; }
      if (h.k === 'y') sinif.push('kesik');
      if (alt) sinif.push('aa');
      if (son) sinif.push('son');
      acik = alt;
      return `<div class="${sinif.join(' ')}">${i > 0 && h.k !== 'y' && h.k !== 'a' ? PN_OK : ''}${h.html || ''}</div>`;
    });
  };
  const dugum = (x, d, st, adGor) => {
    const k = tur(st), et = `${adGor} · ${DAD[d] || d}`;
    if (k === 's') {
      const ey = pnEylem(x, d), sr = siraMi(x, d), kisaEy = x.dikey && ey === 'Tarzı onayla' ? 'Onayla' : ey;   // dar short sütununa sığsın
      return { k, html: `${sr ? '<span class="pn-sirae" aria-hidden="true">SIRADAKİ</span>' : ''}<button class="pn-p${sr ? ' sira' : ''}" data-pngit="${esc(x.id)}" data-durak="${d}" title="${esc(ey)}" aria-label="${esc(et)}: sende, ${esc(ey)}${sr ? ', sıradaki iş' : ''}">${esc(kisaEy)}</button>` };
    }
    const ad = { b: 'bitti', c: "Claude'da", r: 'sırada' }[k];
    return { k, html: `<button class="pn-d ${k}" data-pngit="${esc(x.id)}" data-durak="${d}" aria-label="${esc(et)}: ${ad}"><i>${k === 'b' ? PN_CHECK : ''}</i></button>` };
  };
  const hucUzun = x => DURAK_L.map(([d]) => { const st = durakDurum(x, d); if (st === 'sende') say[d]++; return dugum(x, d, st, x.ad); });
  const hucShort = v => DURAK_L.map(([d]) => { const sd = SATIR_S[d]; if (!sd) return { k: 'y' }; const st = durakDurum(v, sd); if (st === 'sende') say[d]++; return dugum(v, sd, st, 'Short ' + (v.no || '')); });
  const hucAday = (x, a) => DURAK_L.map(([d], i) => {
    if (i === 0) return { k: 'a' };
    if (d !== 'kesim') return { k: 'x' };
    say.kesim += a.bek;
    const sr = !!q0 && q0.tur === 'kesit' && q0.x.id === x.id, et = `${x.ad}, kesit adayları`;
    if (a.bek) return { k: 's', html: `${sr ? '<span class="pn-sirae" aria-hidden="true">SIRADAKİ</span>' : ''}<button class="pn-p${sr ? ' sira' : ''}" data-pnaday="${esc(x.id)}" aria-label="${esc(et)}: ${a.bek} aday seni bekliyor${a.onay ? ', ' + a.onay + ' onaylı' : ''}${sr ? ', sıradaki iş' : ''}">${a.bek} aday</button>` };
    if (a.onay) return { k: 'c', html: `<button class="pn-d c" data-pnaday="${esc(x.id)}" aria-label="${esc(et)}: ${a.onay} aday onaylandı, Claude shortlarını açacak"><i></i></button>` };
    return { k: 's', html: `<button class="pn-p gri" data-pnaday="${esc(x.id)}" aria-label="${esc(et)}: ${a.sonra} aday sonra bakılacak">${a.sonra} sonra</button>` };
  });
  const uzunH = uzun.map(x => {
    const n = x.taslak ? 0 : durakSira(x).filter(([d]) => durakDurum(x, d) === 'sende').length;
    const alt = x.taslak ? 'Claude bakacak' : n ? `<em>${n} iş sende</em>` : x.bitti ? 'Bitti' : (akisK(x) ? "Claude'da: " + esc(DAD[akisK(x)] || akisK(x)) : '');
    return { bas: `<button class="pn-uz" data-pngit="${esc(x.id)}" data-durak="pipeline" aria-label="${esc(x.ad)}: videonun ekranı"><span class="k"${pnBg(x.kapak || x.thumb)}></span><b>${esc(x.ad)}</b><small>${[x.sure ? esc(x.sure) : '', alt].filter(Boolean).join(' · ')}</small></button>`, hucre: hucUzun(x) };
  });
  const kisaH = kisalar.map(c => {
    if (c.tur === 'aday') {
      const a = c.a, alt = a.bek ? `<small class="kir">${a.bek} aday</small>` : a.onay ? `<small>${a.onay} onaylı</small>` : `<small>${a.sonra} sonra</small>`;
      return { aday: true, bas: `<button class="pn-ks ad" data-pnaday="${esc(c.x.id)}" aria-label="${esc(c.x.ad)}: kesit adayları, Shorts bölümünde aç"><span class="k ad"><strong>${a.bek || a.onay || a.sonra}</strong><span>aday</span></span><b>${esc(kisaAd(c.x.ad))} adayları</b>${alt}</button>`, hucre: hucAday(c.x, a) };
    }
    const v = c.x, sd = ilkSende(v), dur = sd ? pnEylem(v, sd) : v.bitti ? 'Bitti' : "Claude'da";
    return { bas: `<button class="pn-ks" data-pngit="${esc(v.id)}" data-durak="pipeline" aria-label="Short ${esc(v.no || '')}${v.alt ? ', ' + esc(v.alt) : ''}: shortun ekranı"><span class="k"${pnBg(v.kapak || v.thumb)}></span><b>Short ${esc(v.no || '')}</b><small${sd ? ' class="kir"' : ''}>${esc(dur)}</small></button>`, hucre: hucShort(v) };
  });
  if (!uzun.length) { el.innerHTML = `<div class="pn-bas"><div class="pn-baslik"><h1>Pano</h1><p>Henüz video yok.</p></div><div class="pn-ozet"><button class="pn-yeni" data-pnyeni="1">${ARTI}Yeni video</button></div></div>`; return; }
  const kolU = uzunH.map(c => kolon('uzun', c.hucre)), kolK = kisaH.map(c => kolon(c.aday ? 'aday' : 'short', c.hucre));
  const hucre = (kol, i) => kol[i];
  const sutun = `grid-template-columns:180px repeat(${uzun.length}, minmax(190px, 1.6fr))${kisaH.length ? ` 24px repeat(${kisaH.length}, minmax(82px, 1fr))` : ''}`;
  const minG = 180 + uzun.length * 190 + (kisaH.length ? 24 + kisaH.length * 82 : 0);
  const grpYazi = [];
  uzun.forEach(x => { const n = shortlari(x).length; if (n) grpYazi.push(`${esc(x.ad)}${adEk(x.ad, 'in')} ${n} shortu`); });
  uzun.forEach(x => { if (kisalar.some(k => k.tur === 'aday' && k.x.id === x.id)) grpYazi.push(`${esc(x.ad)}${adEk(x.ad, 'in')} kesit adayları`); });
  const h = [];
  h.push('<div class="pn-grp as">Aşamalar</div>', `<div class="pn-grp" style="grid-column:span ${uzun.length}">Uzun videolar</div>`);
  if (kisaH.length) h.push('<div class="pn-ayr" aria-hidden="true"></div>', `<div class="pn-grp" style="grid-column:span ${kisaH.length}">Shorts${grpYazi.length ? ` <span>· ${grpYazi.join(' ve ')}</span>` : ''}</div>`);
  h.push('<div class="pn-kir">Kırmızı sayı: o aşamada seni bekleyen iş</div>');
  uzunH.forEach(c => h.push(c.bas));
  if (kisaH.length) { h.push('<div class="pn-ayr" aria-hidden="true"></div>'); kisaH.forEach(c => h.push(c.bas)); }
  DURAK_L.forEach(([d, ad], i) => {
    const sd = SATIR_S[d], altAd = sd && sd !== d ? `shortta ${DAD[sd]}` : '';
    h.push(`<div class="pn-as"><span class="n">${i + 1}</span><span class="ad"><b>${ad}</b>${altAd ? `<small>${altAd}</small>` : ''}</span>${say[d] ? `<span class="say" aria-label="${say[d]} iş seni bekliyor">${say[d]}</span>` : ''}</div>`);
    kolU.forEach(k => h.push(hucre(k, i)));
    if (kisaH.length) { h.push('<div class="pn-ayr" aria-hidden="true"></div>'); kolK.forEach(k => h.push(hucre(k, i))); }
  });
  const cip = (t, kir) => `<span class="pn-cip${kir ? ' kir' : ''}">${t}</span>`;
  const ozet = [toplam ? cip(`Sende ${toplam} iş`, true) : cip('Sende iş yok'), cip(`${uzun.length} uzun video`)];
  if (shSay) ozet.push(cip(`${shSay} short`)); if (adayBek) ozet.push(cip(`${adayBek} kesit adayı`));
  if (q0) ozet.push(`<button class="pn-sira" data-pnsira="1">Sıradaki: ${esc(q0.ad)}<svg width="14" height="14" viewBox="0 0 16 16" aria-hidden="true"><path d="M3 8h10M9 4l4 4-4 4" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/></svg></button>`);
  ozet.push(`<button class="pn-yeni" data-pnyeni="1">${ARTI}Yeni video</button>`);
  // dar ekran: video başına dikey liste
  const mobil = uzun.map(x => {
    const n = x.taslak ? 0 : durakSira(x).filter(([d]) => durakDurum(x, d) === 'sende').length;
    const sat = durakSira(x).map(([d, ad]) => { const st = durakDurum(x, d); return `<li class="${st}"><button data-pngit="${esc(x.id)}" data-durak="${d}"><i aria-hidden="true"></i>${ad}<small>${st === 'sende' ? esc(pnEylem(x, d)) : st === 'simdi' ? "Claude'da" : st === 'sirada' ? 'Sırada' : 'Bitti'}</small></button></li>`; }).join('');
    const a = x.taslak ? null : pnAday(x);
    const ek = (a ? `<li class="${a.bek ? 'sende' : 'simdi'} shs"><button data-pnaday="${esc(x.id)}"><i aria-hidden="true"></i>Kesit adayları<small>${a.bek ? a.bek + ' aday' : a.onay ? a.onay + ' onaylı' : a.sonra + ' sonra'}</small></button></li>` : '') +
      shortlari(x).map(v => { const sd = ilkSende(v); return `<li class="${sd ? 'sende' : v.bitti ? 'gecti' : 'simdi'} shs"><button data-pngit="${esc(v.id)}" data-durak="${sd || 'pipeline'}"><i aria-hidden="true"></i>Short ${esc(v.no || '')}<small>${esc(sd ? pnEylem(v, sd) : v.bitti ? 'Bitti' : "Claude'da")}</small></button></li>`; }).join('');
    return `<section class="pn-mv"><button class="pn-mvb" data-pngit="${esc(x.id)}" data-durak="pipeline"><span class="k"${pnBg(x.kapak || x.thumb)}></span><span><b>${esc(x.ad)}</b><small>${[x.sure ? esc(x.sure) : '', n ? `<em>${n} iş sende</em>` : ''].filter(Boolean).join(' · ')}</small></span></button><ol class="pn-ml">${sat}${ek}</ol></section>`;
  }).join('');
  el.innerHTML = `<div class="pn-bas"><div class="pn-baslik"><h1>Pano</h1><p>Her sütun bir video; aşamalar yukarıdan aşağı akar. Kırmızı olan seni bekliyor, tıklayınca o ekran açılır.</p></div><div class="pn-ozet">${ozet.join('')}</div></div>` +
    `<div class="pn-kutu"><div class="pn-iz" style="${sutun};min-width:${minG}px">${h.join('')}</div></div>` +
    `<div class="pn-mob">${mobil}</div>` +
    `<div class="pn-lej"><span><i class="lj-bek"></i>Seni bekliyor</span><span><i class="lj-bit">${PN_CHECK.replace('width="12" height="12"', 'width="9" height="9"')}</i>Bitti</span><span><i class="lj-cl"></i>Claude'da</span><span><i class="lj-sr"></i>Sırada</span>${kisaH.length ? '<span><i class="lj-yk"></i>Bu videoda yok (shortta Ham ve Ses)</span>' : ''}<span class="lj-ip">Sütunun başlığına tıklayınca videonun ekranı, düğüme tıklayınca o aşama açılır.</span></div>`;
}
function pnAc(id, d) {
  const x = vbul(id); if (!x) return;
  window.scrollTo(0, 0);
  if (x.ana) sec(x, d); else { git('inceleme'); sec(x, d); }
}
$('#logoBtn').addEventListener('click', () => { git('pano'); window.scrollTo(0, 0); });
$('#ek-pano').addEventListener('click', e => {
  const t = e.target;
  const a = t.closest('[data-pnaday]'); if (a) { const x = vbul(a.dataset.pnaday); if (x) { if (!shv.paused) shv.pause(); shVid = x.id; shSec = null; shd = null; git('shorts'); } return; }
  const g = t.closest('[data-pngit]'); if (g) { pnAc(g.dataset.pngit, g.dataset.durak || undefined); return; }
  if (t.closest('[data-pnsira]')) { siraGit(); return; }
  if (t.closest('[data-pnyeni]')) yeniAc();
});
// aşama sayfası: solda videonun kartı ve aşamaları
function asmSol() {
  const x = cur, el = $('#liste'); if (!x) { el.innerHTML = ''; return; }
  const sira = durakSira(x), kp = x.kapak || x.thumb || '';
  let kart;
  if (x.yerel) kart = `<div class="asol-kart"><span class="k"></span><b>Yeni video</b><small>Formu doldur</small></div>`;
  else if (x.dikey) {
    const a = x.ana ? vbul(x.ana) : null;
    kart = `<button class="asol-kart dikey" data-asmgenel="1" aria-current="${gor === 'pipeline'}" aria-label="Short ${esc(x.no || '')}: genel bakış"><span class="k"${pnBg(kp)}></span><span class="y"><b>Short ${esc(x.no || '')}</b>${x.alt ? `<span>${esc(x.alt)}</span>` : ''}<small>${[a ? esc(a.ad) + adEk(a.ad, 'dan') : '', x.sure ? esc(x.sure) : ''].filter(Boolean).join(' · ')}</small></span></button>`;
  } else {
    const n = x.taslak ? 0 : sira.filter(([d]) => durakDurum(x, d) === 'sende').length;
    kart = `<button class="asol-kart" data-asmgenel="1" aria-current="${gor === 'pipeline'}" aria-label="${esc(x.ad)}: genel bakış"><span class="k"${pnBg(kp)}></span><b>${esc(x.ad)}</b><small>${[x.sure ? esc(x.sure) : '', n ? `<em>${n} iş sende</em>` : x.taslak ? 'Claude bakacak' : ''].filter(Boolean).join(' · ')}</small></button>`;
  }
  const li = ([d, ad]) => {
    const st = durakDurum(x, d), bu = d === gor;
    const alt = x.yerel ? (d === 'ham' ? 'Sende · formu doldur' : 'Sırada') : st === 'sende' ? 'Sende · ' + kucuk(pnEylem(x, d)) : st === 'simdi' ? "Claude'da" : st === 'sirada' ? 'Sırada' + (!x.dikey && d === 'ses' ? ' · Video onayından sonra' : '') : 'Bitti';
    return `<li class="${st}${bu ? ' bu' : ''}"><button data-asmgor="${d}" aria-current="${bu ? 'step' : 'false'}"${x.yerel && d !== 'ham' ? ' disabled' : ''}><i aria-hidden="true">${st === 'gecti' || st === 'onay' ? PN_CHECK : ''}</i><span><b>${ad}</b><small>${esc(alt)}</small></span></button></li>`;
  };
  el.innerHTML = kart + `<ol class="asol-yol" aria-label="Aşamalar">${sira.map(li).join('')}</ol>`;
}
$('#liste').addEventListener('click', e => {
  const g = e.target.closest('[data-asmgor]'); if (g) { if (g.dataset.asmgor !== gor) sec(cur, g.dataset.asmgor); return; }
  if (e.target.closest('[data-asmgenel]') && gor !== 'pipeline') sec(cur, 'pipeline');
});
$('#kirinti').addEventListener('click', e => { if (e.target.closest('[data-pnpano]')) { git('pano'); window.scrollTo(0, 0); } });
$('#asmDug').insertBefore($('#onay'), $('#asmGit'));
$('#asmIs').addEventListener('click', e => {
  const b = e.target.closest('#asmGit'); if (!b) return;
  if (b.dataset.ekran) { git(b.dataset.ekran); return; }
  const x = vbul(b.dataset.vid); if (x && b.dataset.durak) sec(x, b.dataset.durak);
});
// aşamanın başlığı ve açıklaması
function asmAcik(x, d, st) {
  const g = G || {}, t = g.tip, b = bilgi(x, d);
  if (x.yerel) return "Yeni videonun ham dosyalarını, mikrofon kaydını ve scriptini ver; Claude kaydı açar.";
  if (d === 'kesitler') return 'Bütün scriptten bir aralık seç ve kesit olarak öner; Claude shortunu açar.';
  if (t === 'kesim') return `Claude scripti okuyup ${x.kesim ? x.kesim.kesimler.length : ''} kesim önerdi. Her birini tek tıkla tut ya da at; toplam süre o anda değişir.`;
  if (t === 'harita') return `Kurgu haritası scriptin üstünde${x.haritaMetin ? `: ${x.haritaMetin.ogeler.length} öğe, söylendikleri yerde` : ''}. Türleri tek tek onaylarsın.`;
  if (t === 'kareler') return x.dikey ? `Shortun ${x.kareler ? x.kareler.length + ' sahnesi' : 'sahneleri'} 9:16. Yazıya ve zamana not bırakırsın; Claude shortun koduyla yeniden çizer.` : `${x.kareler ? x.kareler.length + ' sahne' : 'Sahneler'} kart kart. Yazıyı, zamanı ve süreyi değiştirirsin; Claude değişikliği videoya çizer.`;
  if (t === 'oynatici') return ({ onizleme: `Açılış dahil ilk dakikalar, ${g.surum || ''}. İzle, bu ana not bırak ya da onayla; onaylanınca bütün video çizilir.`, video: `Bütün video, ${g.surum || ''}. Zaman kodlu not bırak ya da onayla.`, pilot: `Shortun ilk 10–20 saniyesi, ${g.surum || ''}. İzle, not bırak ya da onayla.`, short: `Tam short, ${g.surum || ''}. İzle, zaman kodlu not bırak ya da onayla.` })[d] || b.o || '';
  if (t === 'ses') return 'Her ses türünde videodaki sesi tut ya da önerilerden birini seç; seçenekler burada dinlenir. Sonra onaylarsın.';
  if (t === 'tarz') return g.secili ? 'Bu shortun tarzı seçildi ve onaylandı.' : 'Üç tarzın örneğini izle, birini seç. Seçmezsen önerimle onaylanır; art arda aynı tarz önerilmez.';
  if (t === 'kesit') return 'Shortun uzun videodaki aralığı. Başını ve sonunu scriptin üstünde ayarlarsın.';
  if (t === 'yayin') return "Yayın günü Takvim'den. Yayından sonra izleyici tutma eğrisi katmanların üstüne gelir; Claude'un çıkardığı dersi Markaya eklersin ya da eklemezsin.";
  if (t === 'ham') return 'Ham dosyalar ve kayıt: ham çekimin yeri, ayrı mikrofon kaydı, script ve renk.';
  if (st === 'gecti' || st === 'onay') return `Bu aşama bitti: ${kucuk(b.o || '')}.`;
  if (st === 'sende') return b.s || '';
  if (!x.dikey && d === 'ses') return 'Video onaylanınca tek tur: efektler kanalın sözlüğüyle yerleşir, müzik bölüm başlarında değişir. Senden yalnız müzik ve yeni öğe tiplerinin sesi istenir.';
  if (st === 'simdi') return `Claude bu aşamada: ${kucuk(b.c || '')}`;
  return `${acilir(x, d)} Claude ${kucuk(b.c || '')}`;
}
function acilir(x, d) {   // "Video onaylanınca"
  const sira = durakSira(x).map(([k]) => k), i = sira.indexOf(d);
  if (i > 0) return `${DAD[sira[i - 1]]} onaylanınca`;
  return x.dikey ? 'Kesit adayı onaylanınca' : 'Yeni video açılınca';
}
function asmBasCiz() {
  const el = $('#asamaBas'); if (!el) return;
  if (!G || !cur || G.tip === 'pipeline') { el.classList.add('gizli'); return; }
  const st = cur.yerel ? 'sende' : durakDurum(cur, gor), ad = gor === 'kesitler' ? 'Yeni kesit' : (DAD[gor] || gor);
  const rozet = gor === 'kesitler' ? '' : `<span class="asm-dur ${st}">${{ sende: 'Sende', onay: 'Onaylandı', simdi: "Claude'da", gecti: 'Bitti', sirada: 'Sırada' }[st]}</span>`;
  el.innerHTML = `<div class="s1"><h1>${esc(ad)}</h1>${rozet}</div><p>${esc(asmAcik(cur, gor, st))}</p>`;
  el.classList.remove('gizli');
}
// sağda o aşamada yapılacak iş
function asmIsVeri() {
  const x = cur, d = gor, g = G || {}, t = g.tip, st = x.yerel ? 'sende' : durakDurum(x, d), onayli = !!(g.onay && bul('onaylar', g.onay));
  if (x.yerel || t === 'ham') return { et: 'Ham', bas: x.yerel ? 'Yeni video' : (x.taslak ? 'Form gönderildi' : 'Dosyalar'), acik: x.yerel ? 'Formu doldurup gönder; Claude dosyalara bakar, eksik varsa burada söyler.' : x.taslak ? 'Claude dosyalara bakacak; eksik varsa burada söyler.' : BILGI.ham.s };
  if (d === 'kesitler') return { et: 'Yeni kesit', bas: 'Aralık seç', acik: 'Scriptte bir kelimeye tıkla ya da ara; baş ve sonu ayarlayıp kesit olarak öner.' };
  if (t === 'kesim' && x.kesim) {
    const K = x.kesim, sec_ = new Set(kesimSecili()), kaz = K.kesimler.filter(k => sec_.has(k.no)).reduce((a, k) => a + k.b - k.a, 0);
    return { et: 'Kesimden sonra', bas: dk(K.sure - kaz), buyuk: true, alt: `${zamanDan(K.sure)} −${dk(kaz)} · ${sec_.size} kesim`, acik: onayli ? 'Onaylandı; Claude seçtiğin kesimleri uygulayacak, yeni sürüm panoya gelecek.' : 'Onaylayınca Claude seçtiğin kesimleri uygular; yeni sürüm panoya gelir.' };
  }
  if (t === 'tarz') {
    const o = tarzBul(g.oneri), sc = tarzSecili(), s_ = tarzBul(sc);
    if (g.secili) return { et: 'Tarz', bas: s_ ? `${s_.ad} · ${s_.alt}` : '', acik: 'Bu short bu tarzla yapıldı.' };
    if (s_ && sc !== g.oneri) return { et: 'Seçimin', bas: `${s_.ad} · ${s_.alt}`, alt: o ? `Önerim ${o.ad} · ${o.alt}` : '', acik: onayli ? 'Onaylandı; tarz tablosuna yazılacak, sıradaki aşama Kareler.' : 'Onaylayınca tarz tablosuna yazılır; sıradaki aşama Kareler.' };
    return { et: 'Önerim', bas: o ? `${o.ad} · ${o.alt}` : 'Tarz seç', alt: [g.neden || '', 'Seçmezsen önerimle onaylanır.'].filter(Boolean).join(' '), acik: onayli ? 'Onaylandı; tarz tablosuna yazılacak, sıradaki aşama Kareler.' : 'Onaylayınca tarz tablosuna yazılır; sıradaki aşama Kareler.' };
  }
  if (t === 'oynatici') {
    const e = (g.eksik || []).length, dg = (g.degisen || []).length;
    const sonra = { onizleme: 'Onaylayınca Claude bütün videoyu çizer.', video: 'Onaylayınca sıradaki aşama Ses.', pilot: 'Onaylayınca Claude tam shortu çizer.', short: "Onaylayınca short biter; yayın günü Takvim'den." }[d] || '';
    return { et: `${DAD[d] || d}${g.surum ? ' · bu sürüm' : ''}`, bas: g.surum || '', alt: [g.ek || (dg ? `${dg} yer değişti` : ''), e ? `${e} malzeme bekleniyor` : ''].filter(Boolean).join(' · '), acik: onayli ? 'Onaylandı.' : st === 'sende' ? sonra : '' };
  }
  if (t === 'ses' && x.ses) {
    const n = x.ses.turler.length, k = x.ses.turler.filter(q => { const dd = sesDoc(q.k); return dd && dd.secim; }).length;
    return { et: 'Seçili', bas: `${k}/${n} tür`, buyuk: true, alt: 'Seçmediğin türlerde videodaki ses kalır.', acik: onayli ? 'Onaylandı; Claude seçtiklerini karışıma koyacak.' : 'Onaylayınca Claude seçtiklerini karışıma koyar; yeni sürüm panoya gelir.' };
  }
  if (t === 'harita') return { et: 'Harita', bas: x.haritaMetin ? `${x.haritaMetin.ogeler.length} öğe` : (g.surum || ''), buyuk: !!x.haritaMetin, alt: g.surum || '', acik: 'Türleri aşağıdaki listeden onaylarsın; harita onaylanmadan çizim başlamaz.' };
  if (t === 'kareler') return { et: 'Sahneler', bas: x.kareler ? `${x.kareler.length} sahne` : (g.surum || ''), buyuk: !!x.kareler, alt: x.kareler && !x.dikey ? `${x.kareler.filter(k => k.canli).length} sahne panoda canlı düzenlenir` : (g.surum || ''), acik: x.dikey ? 'Bir sahneyi aç; yazıya ve zamana not bırak.' : 'Bir sahneyi aç; yazıyı, zamanı ve süreyi değiştir. Claude değişikliği videoya çizer.' };
  if (t === 'kesit') { const k = bul('kesit', x.id), bas = k ? k.bas : g.bas, son = k ? k.son : g.son, ana = x.ana ? vbul(x.ana) : null; return { et: 'Kesit', bas: bas != null && son != null ? `${Math.round(son - bas)} sn` : '', buyuk: bas != null, alt: bas != null && son != null ? `${ana ? ana.ad + ' videosunda' : 'Uzun videoda'} ${kisa(bas)}–${kisa(son)}` : '', acik: 'Başını ve sonunu scriptin üstünde ayarla, sonra Kaydet.' }; }
  if (t === 'yayin') { const tk = tkKayit(x.id); return { et: 'Yayın günü', bas: tk && tk.gun ? gunUzun(tk.gun) : "Takvim'de yok", alt: tk && tk.saat ? 'Saat ' + tk.saat : '', git: { ad: "Takvim'i aç", ekran: 'takvim' }, acik: 'Yayından sonra izleyici tutma eğrisi burada katmanların üstüne gelir.' }; }
  // ekranı olmayan aşama: kendi boş hali
  if (st === 'gecti' || st === 'onay') { const s0 = ilkSende(x); return { et: 'Bitti', bas: DAD[d] || d, acik: 'Bu aşama tamamlandı.', git: s0 ? { ad: `${YONE[s0] || DAD[s0]} git`, vid: x.id, durak: s0 } : null }; }
  if (st === 'sende') return { et: 'Sende', bas: pnEylem(x, d), acik: bilgi(x, d).s || '' };
  const sira = durakSira(x).map(([k]) => k), i = sira.indexOf(d), a = sira.indexOf(akisK(x));
  const zin = (a >= 0 && a < i ? sira.slice(a, i + 1) : [d]).filter(k => k === d || !['gecti', 'onay'].includes(durakDurum(x, k)));
  let ilk = null;
  const zl = zin.map(k => {
    const s2 = durakDurum(x, k), ad = (DAD[k] || k) + (k === 'video' && !x.dikey ? ' (1080p)' : '');
    let alt = k === d ? 'Burada açılır' : s2 === 'sende' ? (ilk ? 'Sende' : 'Sende · önce bunu bitir') : s2 === 'simdi' ? "Claude'da" : 'Sırada';
    if (k !== d && s2 === 'sende' && !ilk) ilk = k;
    return `<li class="${k === d ? 'sirada' : s2}"><i aria-hidden="true"></i><span><b>${esc(ad)}</b><small>${esc(alt)}</small></span></li>`;
  }).join('');
  return { et: 'Ne zaman açılır', bas: acilir(x, d), zincir: `<ol class="asm-zin">${zl}</ol>`, acikUst: burada(x, d), git: ilk ? { ad: `${YONE[ilk] || DAD[ilk]} git`, vid: x.id, durak: ilk } : null };
}
function asmIsCiz() {
  const k = $('#asmIs'); if (!k) return;
  if (!G || !cur || G.tip === 'pipeline') { k.classList.add('gizli'); return; }
  const o = asmIsVeri();
  k.classList.remove('gizli');
  $('#asmEt').textContent = o.et || '';
  $('#asmIc').innerHTML = (o.bas ? `<div class="bas${o.buyuk ? ' buyuk' : ''}">${esc(o.bas)}</div>` : '') + (o.alt ? `<div class="alt">${esc(o.alt)}</div>` : '') + (o.zincir || '') + (o.acikUst ? `<p class="acik">${esc(o.acikUst)}</p>` : '');
  $('#asmIc2').innerHTML = o.acik ? `<p class="acik">${esc(o.acik)}</p>` : '';
  const b = $('#asmGit');
  if (o.git) { b.textContent = o.git.ad; b.dataset.ekran = o.git.ekran || ''; b.dataset.vid = o.git.vid || ''; b.dataset.durak = o.git.durak || ''; b.classList.remove('gizli'); }
  else b.classList.add('gizli');
}
function asmCiz() { asmBasCiz(); asmIsCiz(); }
function muzikBlok(x) {
  const bol = x.shBolum && x.shBolum.length ? x.shBolum.map(q => q.ad) : [];
  const yer = bol.length ? `<div class="izg">${bol.map(a => `<div class="yer"><b>${esc(a)}</b><small>Parça önerisi Video onayından sonra gelir</small></div>`).join('')}</div>` : '<p class="c">Bölümler belli olunca her bölüm başına bir parça önerilir.</p>';
  return `<section class="blok"><h3>Müzik <span>· bölüm başlarında değişir</span></h3>${yer}<p class="dip">Epidemic Sound'dan. Geçiş 15 saniye; müzik konuşmanın 22 dB altında, siyah ekranın altında kısılmaz.</p></section>`;
}''')

# test kancaları
rep("sec(location.hash === '#short' && shIlkShort() ? shIlkShort() : cur); markaCiz(); refCiz(); kutuCiz(); goster(location.hash.slice(1));",
    "window.__pano.asm = () => ({ bas: ($('#asamaBas').textContent || '').trim(), is: ($('#asmIs').textContent || '').trim(), gizli: $('#asmIs').classList.contains('gizli'), sol: ($('#liste').textContent || '').trim() });\n"
    "sec(location.hash === '#short' && shIlkShort() ? shIlkShort() : cur); markaCiz(); refCiz(); kutuCiz(); goster(location.hash.slice(1));")

open('sablon.html', 'w', encoding='utf-8').write(s)
print('sablon.html', len(s.encode('utf-8')), 'bayt')
