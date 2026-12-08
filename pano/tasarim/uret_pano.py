# ContentOS pano tasarım önizlemesi (Design tuvali) — statik işaretleme üretir
import json, html, datetime
R = '/mnt/user-data/outputs/artifacts/b798e1e2/project/'
B = {'ke': '/_blob/74c3eeef1070c4ea1b5be4f81d9c7b1c', 'ajan': '/_blob/d8444c6922c9af16db5cd0d7b58ebd5a', 's01': '/_blob/cce899849ea9fd8363cd0bc6331b437d',
     's11': '/_blob/02746a291d82a665e2e8a3b044307bf0', 's02': '/_blob/67acb85fe8f15e096bd4158f4d1800a9', 's03': '/_blob/272fa370132e3ea0b2c2effc10077a29',
     's04': '/_blob/358bba5807da80a06b92258390b9eca1', 's06': '/_blob/47212c537bee82b3a2098f1ac225df41', 's12': '/_blob/f70065ed8e46844363e501ba2ba86893', 's13': '/_blob/c36d02eebc747cfc380da3cf465d3f40'}
e = lambda s: html.escape(s, quote=True)
INK, INK2, SOL, SIS, C1, C2, C3, C4, YUZ, KIR, KIRD = '#F9F9F9', '#D0CACA', '#8C8784', '#57534F', '#24221F', '#2C2A27', '#34312D', '#3A3733', '#0D0C0A', '#FD2D2D', '#E00500'
FONT = 'Archivo, system-ui, sans-serif'
# aşamalar: uzun video adı, shorttaki karşılığı, bekleyen sayısı
ASAMA = [('Ham', '', 0), ('Kesim', 'shortta Kesit', 14), ('Harita', 'shortta Tarz', 6), ('Kareler', '', 0), ('Önizleme', 'shortta Pilot', 1), ('Video', 'shortta Short', 2), ('Ses', '', 1), ('Yayın', '', 0)]
# durumlar: b bitti, s sende (etiket), r sırada, y bu videoda yok
UZUN = [
  dict(id='ke', ad='Kendini Eğit', meta='28:23', is_='2 iş sende', img=B['ke'], d=['b', ('s', 'Kesimleri seç', True), 'b', 'b', ('s', 'Önizlemeyi izle', False), 'r', 'r', 'r']),
  dict(id='ajan', ad='Ajan', meta='28:54', is_='2 iş sende', img=B['ajan'], d=['b', 'b', 'b', 'b', 'b', ('s', "v17'yi onayla", False), ('s', 'Sesi seç', False), 'r']),
]
TARZ = ['y', 'b', ('s', 'Tarz seç', False), 'r', 'r', 'r', 'y', 'r']
KISA = [
  dict(id='aday', ad='KE adayları', is_='13 aday', aday=True, d=['a', ('s', '13 aday', False), 'x', 'x', 'x', 'x', 'x', 'x']),
  dict(id='s01', ad='Short 01', is_='Bitti', img=B['s01'], d=['y', 'b', 'b', 'b', 'b', 'b', 'y', 'r']),
  dict(id='s02', ad='Short 02', is_='Tarz seç', img=B['s02'], d=TARZ), dict(id='s03', ad='Short 03', is_='Tarz seç', img=B['s03'], d=TARZ),
  dict(id='s04', ad='Short 04', is_='Tarz seç', img=B['s04'], d=TARZ), dict(id='s06', ad='Short 06', is_='Tarz seç', img=B['s06'], d=TARZ),
  dict(id='s11', ad='Short 11', is_='Onayla', img=B['s11'], d=['y', 'b', 'b', 'b', 'b', ('s', 'Onayla', False), 'y', 'r']),
  dict(id='s12', ad='Short 12', is_='Tarz seç', img=B['s12'], d=TARZ), dict(id='s13', ad='Short 13', is_='Tarz seç', img=B['s13'], d=TARZ),
]
ACIK, KOYU = '#8C8784', C2
CHECK = f'<svg width="12" height="12" viewBox="0 0 12 12" aria-hidden="true"><path d="M2.5 6.3l2.3 2.3 4.7-5" fill="none" stroke="#111111" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"></path></svg>'
def cizgi(ust, renk, kesik):
    bg = f'repeating-linear-gradient(to bottom, {renk} 0 4px, transparent 4px 8px)' if kesik else renk
    yer = 'top: 0; height: 50%' if ust else 'top: 50%; bottom: 0'
    return f'<span aria-hidden="true" style="position: absolute; left: 50%; {yer}; width: 2px; margin-left: -1px; background: {bg}"></span>'
def ok(renk):
    return f'<svg aria-hidden="true" width="10" height="6" viewBox="0 0 10 6" style="position: absolute; left: 50%; top: 9px; margin-left: -5px"><path d="M1 1l4 4 4-4" fill="none" stroke="{renk}" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"></path></svg>'
def tip(x): return x[0] if isinstance(x, tuple) else x
LINK = {('Kendini Eğit', 'Kesim'): 'KE-Kesim.dc.html', ('Kendini Eğit', 'Ses'): 'KE-Ses.dc.html', ('Short 04', 'Tarz'): 'S04-Tarz.dc.html'}
def hucre(vid, ad_asama, d, onceki, i, son):
    t = tip(d); ust_renk = ACIK if (i == 0 or tip(onceki) in ('b', 'y', 'a')) else KOYU
    if t == 'x': return '<div style="height: 88px; border-top: 1px solid #1A1816"></div>'
    parca = []
    if t in ('y', 'a'):
        renk = ACIK if t == 'y' and ust_renk == ACIK else KOYU
        parca += [cizgi(True, renk, True), cizgi(False, renk, True)]
    else:
        parca.append(cizgi(True, ust_renk, False))
        if not son: parca.append(cizgi(False, ACIK if t == 'b' else KOYU, False))
        if i > 0: parca.append(ok(ust_renk))
    if t == 'b':
        parca.append(f'<span role="img" aria-label="{e(vid)} · {e(ad_asama)}: bitti" style="position: relative; width: 24px; height: 24px; border-radius: 50%; background: {INK2}; display: grid; place-items: center">{CHECK}</span>')
    elif t == 's':
        etiket, sira = d[1], d[2]
        halka = '0 0 0 2px #0D0C0A, 0 0 0 4px #F9F9F9' if sira else '0 0 0 4px rgba(224, 5, 0, 0.2)'
        ust_et = f'<span style="position: absolute; top: 14px; left: 50%; transform: translateX(-50%); font-size: 10px; font-weight: 700; letter-spacing: 0.08em; color: {INK}">SIRADAKİ</span>' if sira else ''
        href = LINK.get((vid, ad_asama))
        stil = f'position: relative; display: inline-flex; align-items: center; max-width: 94%; padding: 5px 11px; border: 0; border-radius: 999px; background: {KIRD}; color: #FFFFFF; font: 700 12px/1.3 {FONT}; white-space: nowrap; overflow: hidden; text-overflow: ellipsis; box-shadow: {halka}; cursor: pointer; text-decoration: none'
        etk = f'{e(vid)} · {e(ad_asama)}: sende, {e(etiket)}'
        parca.append(f'{ust_et}<a href="{href}" aria-label="{etk}" style="{stil}">{e(etiket)}</a>' if href else f'{ust_et}<button type="button" aria-label="{etk}" style="{stil}">{e(etiket)}</button>')
    elif t == 'r':
        halka = f'<span style="position: relative; width: 14px; height: 14px; border-radius: 50%; border: 2px solid {C4}; background: {YUZ}; box-sizing: border-box"></span>'
        href = LINK.get((vid, ad_asama))
        parca.append(f'<a href="{href}" aria-label="{e(vid)} · {e(ad_asama)}: sırada, aç" style="position: relative; width: 44px; height: 44px; border-radius: 50%; display: grid; place-items: center; text-decoration: none">{halka}</a>' if href else halka.replace('<span style=', f'<span role="img" aria-label="{e(vid)} · {e(ad_asama)}: sırada" style=', 1))
    return f'<div style="position: relative; height: 88px; border-top: 1px solid #1A1816; display: flex; align-items: center; justify-content: center">{"".join(parca)}</div>'
AYRAC = '<div aria-hidden="true" style="background: linear-gradient(#34312D, #34312D) center / 1px 100% no-repeat"></div>'
def baslik_uzun(v):
    return (f'<div style="position: relative; display: flex; flex-direction: column; gap: 4px; padding: 14px 14px 26px; box-sizing: border-box">'
            f'<img src="{v["img"]}" alt="{e(v["ad"])} kapağı" style="width: 100%; aspect-ratio: 16 / 9; object-fit: cover; border-radius: 8px; border: 1px solid {C1}; margin-bottom: 6px">'
            f'<span style="font-size: 15px; font-weight: 700; color: {INK}">{e(v["ad"])}</span>'
            f'<span style="font-size: 12px; color: {SOL}">{e(v["meta"])} · <span style="color: {KIR}; font-weight: 600">{e(v["is_"])}</span></span>'
            f'<span aria-hidden="true" style="position: absolute; left: 50%; bottom: 0; height: 14px; width: 2px; margin-left: -1px; background: {ACIK}"></span></div>')
def baslik_kisa(v):
    renk = KIR if v['is_'] not in ('Bitti',) else SOL
    if v.get('aday'):
        gorsel = (f'<span style="width: 52px; height: 92px; border-radius: 6px; border: 1px dashed {C4}; display: flex; flex-direction: column; align-items: center; justify-content: center; color: {INK2}">'
                  f'<span style="font-size: 20px; font-weight: 800; line-height: 1">13</span><span style="font-size: 10px; color: {SOL}">aday</span></span>')
        cizgi_alt = f'<span aria-hidden="true" style="position: absolute; left: 50%; bottom: 0; height: 14px; width: 2px; margin-left: -1px; background: repeating-linear-gradient(to bottom, {C2} 0 4px, transparent 4px 8px)"></span>'
    else:
        gorsel = f'<img src="{v["img"]}" alt="{e(v["ad"])} karesi" style="width: 52px; height: 92px; object-fit: cover; border-radius: 6px; border: 1px solid {C1}">'
        cizgi_alt = f'<span aria-hidden="true" style="position: absolute; left: 50%; bottom: 0; height: 14px; width: 2px; margin-left: -1px; background: {ACIK}"></span>'
    return (f'<div style="position: relative; display: flex; flex-direction: column; align-items: center; gap: 3px; padding: 14px 4px 26px; box-sizing: border-box; text-align: center">'
            f'{gorsel}<span style="margin-top: 5px; font-size: 12px; font-weight: 700; color: {INK}; white-space: nowrap">{e(v["ad"])}</span>'
            f'<span style="font-size: 11px; color: {renk}; font-weight: 600; white-space: nowrap">{e(v["is_"])}</span>{cizgi_alt}</div>')
def asama_hucre(i, a):
    ad, alt, say = a
    rozet = f'<span aria-label="{say} iş seni bekliyor" style="margin-left: auto; min-width: 22px; height: 22px; padding: 0 7px; border-radius: 11px; background: {KIRD}; color: #FFFFFF; font-size: 12px; font-weight: 700; display: grid; place-items: center; box-sizing: border-box">{say}</span>' if say else ''
    altm = f'<span style="font-size: 12px; color: {SOL}">{e(alt)}</span>' if alt else ''
    return (f'<div style="display: flex; align-items: center; gap: 10px; height: 88px; padding: 0 14px 0 18px; border-top: 1px solid #1A1816; box-sizing: border-box">'
            f'<span style="width: 22px; height: 22px; border-radius: 50%; border: 1px solid {C3}; color: {SOL}; font-size: 11px; font-weight: 700; display: grid; place-items: center; flex: none">{i + 1}</span>'
            f'<span style="display: flex; flex-direction: column; gap: 1px; min-width: 0"><span style="font-size: 15px; font-weight: 700; color: {INK}">{e(ad)}</span>{altm}</span>{rozet}</div>')
SUTUN = 'grid-template-columns: 180px repeat(2, minmax(190px, 1.6fr)) 24px repeat(9, minmax(82px, 1fr))'
h = []
# grup başlıkları
h.append(f'<div style="padding: 14px 18px 0; font-size: 12px; font-weight: 600; color: {SOL}">Aşamalar</div>')
h.append(f'<div style="grid-column: span 2; padding: 14px 14px 0; font-size: 12px; font-weight: 600; color: {SOL}">Uzun videolar</div>')
h.append(AYRAC)
h.append(f'<div style="grid-column: span 9; padding: 14px 6px 0; font-size: 12px; font-weight: 600; color: {SOL}">Shorts <span style="font-weight: 400">· Ajan\'ın 8 shortu ve Kendini Eğit\'in kesit adayları</span></div>')
# sütun başlıkları
h.append(f'<div style="display: flex; align-items: flex-end; padding: 0 18px 30px; font-size: 12px; color: {SOL}; line-height: 1.4">Kırmızı sayı: o aşamada seni bekleyen iş</div>')
for v in UZUN: h.append(baslik_uzun(v))
h.append(AYRAC)
for v in KISA: h.append(baslik_kisa(v))
# aşama satırları
for i, a in enumerate(ASAMA):
    son = i == len(ASAMA) - 1
    h.append(asama_hucre(i, a))
    for v in UZUN: h.append(hucre(v['ad'], a[0], v['d'][i], v['d'][i - 1] if i else 'b', i, son))
    h.append(AYRAC)
    kad = {0: 'Ham', 1: 'Kesit', 2: 'Tarz', 3: 'Kareler', 4: 'Pilot', 5: 'Short', 6: 'Ses', 7: 'Yayın'}[i]
    for v in KISA: h.append(hucre(v['ad'], kad, v['d'][i], v['d'][i - 1] if i else 'b', i, son))
grid = ''.join(h)

def nav_b(ad, rozet=''):
    r = f'<span style="min-width: 20px; height: 20px; margin-left: 6px; padding: 0 6px; border-radius: 10px; background: {KIRD}; color: #FFFFFF; font-size: 11px; font-weight: 700; display: inline-grid; place-items: center; box-sizing: border-box">{rozet}</span>' if rozet else ''
    return f'<button type="button" style="display: inline-flex; align-items: center; height: 52px; padding: 0 10px; border: 0; background: none; color: {SOL}; font: 500 15px/1 {FONT}; cursor: pointer">{ad}{r}</button>'
ust = (f'<header style="display: flex; align-items: center; flex-wrap: wrap; gap: 0 24px; min-height: 52px; padding: 0 20px; border-bottom: 1px solid {C1}; box-sizing: border-box">'
       f'<button type="button" aria-label="ContentOS: pano" aria-current="page" style="display: inline-flex; align-items: center; height: 52px; padding: 0 2px; border: 0; border-bottom: 2px solid {KIRD}; background: none; color: {INK}; font: 800 15px/1 {FONT}; letter-spacing: 0.14em; cursor: pointer">CONTENT<span aria-hidden="true" style="display: inline-block; width: 11px; height: 11px; margin: 0 2px; border-radius: 50%; background: {KIRD}"></span>S</button>'
       f'<nav aria-label="Ekranlar" style="display: flex; flex-wrap: wrap">{nav_b("İnceleme")}{nav_b("Shorts", "13")}{nav_b("Marka")}{nav_b("Takvim")}{nav_b("Playground")}</nav>'
       f'<div style="margin-left: auto; display: flex; align-items: center; gap: 8px; padding: 9px 0">'
       f'<button type="button" style="display: inline-flex; align-items: center; gap: 8px; height: 34px; padding: 0 5px 0 12px; border: 1px solid {KIRD}; border-radius: 17px; background: rgba(224, 5, 0, 0.12); color: {INK}; font: 600 13px/1 {FONT}; cursor: pointer">Sıradaki<span style="min-width: 24px; height: 24px; padding: 0 7px; border-radius: 12px; background: {KIRD}; color: #FFFFFF; font-size: 12px; display: inline-grid; place-items: center; box-sizing: border-box">24</span></button>'
       f'<button type="button" style="display: inline-flex; align-items: center; height: 34px; padding: 0 12px; border: 1px solid {C2}; border-radius: 17px; background: none; color: {INK2}; font: 600 13px/1 {FONT}; cursor: pointer">Claude\'a gidecek</button></div></header>')
cip = lambda t, kir=False: f'<span style="display: inline-flex; align-items: center; height: 28px; padding: 0 12px; border-radius: 14px; background: {KIRD if kir else "#161513"}; color: {"#FFFFFF" if kir else INK2}; font-size: 13px; font-weight: {700 if kir else 500}">{t}</span>'
bas = (f'<div style="display: flex; flex-wrap: wrap; align-items: flex-end; gap: 16px 24px">'
       f'<div style="display: flex; flex-direction: column; gap: 6px; flex: 1 1 420px; min-width: 0">'
       f'<h1 style="margin: 0; font-size: 30px; font-weight: 800; letter-spacing: -0.01em; color: {INK}">Pano</h1>'
       f'<p style="margin: 0; font-size: 14px; color: {SOL}">Her sütun bir video; aşamalar yukarıdan aşağı akar. Kırmızı olan seni bekliyor, tıklayınca o ekran açılır.</p></div>'
       f'<div style="display: flex; flex-wrap: wrap; align-items: center; gap: 8px">{cip("Sende 24 iş", True)}{cip("2 uzun video")}{cip("8 short")}{cip("13 kesit adayı")}'
       f'<button type="button" style="display: inline-flex; align-items: center; gap: 8px; height: 36px; padding: 0 14px; border: 1px solid {INK2}; border-radius: 18px; background: none; color: {INK}; font: 600 13px/1 {FONT}; cursor: pointer">Sıradaki: Kendini Eğit · Kesim'
       f'<svg width="14" height="14" viewBox="0 0 16 16" aria-hidden="true"><path d="M3 8h10M9 4l4 4-4 4" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"></path></svg></button></div></div>')
leg_i = lambda isaret, ad: f'<span style="display: inline-flex; align-items: center; gap: 8px">{isaret}{ad}</span>'
lejant = (f'<div style="display: flex; flex-wrap: wrap; align-items: center; gap: 10px 22px; font-size: 12px; color: {SOL}">'
          + leg_i(f'<span style="width: 26px; height: 14px; border-radius: 7px; background: {KIRD}"></span>', 'Seni bekliyor')
          + leg_i(f'<span style="width: 16px; height: 16px; border-radius: 50%; background: {INK2}; display: grid; place-items: center"><svg width="9" height="9" viewBox="0 0 12 12" aria-hidden="true"><path d="M2.5 6.3l2.3 2.3 4.7-5" fill="none" stroke="#111111" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"></path></svg></span>', 'Bitti')
          + leg_i(f'<span style="width: 16px; height: 16px; border-radius: 50%; border: 2px solid {INK2}; box-sizing: border-box; display: grid; place-items: center"><span style="width: 6px; height: 6px; border-radius: 50%; background: {INK2}"></span></span>', "Claude'da")
          + leg_i(f'<span style="width: 14px; height: 14px; border-radius: 50%; border: 2px solid {C4}; box-sizing: border-box"></span>', 'Sırada')
          + leg_i(f'<span style="width: 2px; height: 16px; background: repeating-linear-gradient(to bottom, {SOL} 0 4px, transparent 4px 8px)"></span>', 'Bu videoda yok (shortta Ham ve Ses)')
          + f'<span style="margin-left: auto">Sütunun başlığına tıklayınca videonun ekranı, düğüme tıklayınca o aşama açılır.</span></div>')
govde = (f'<div style="min-height: 1200px; background: radial-gradient(1100px 620px at 100% 0%, #2B0606 0%, rgba(5, 5, 5, 0) 62%), #050505; color: {INK}; font-family: {FONT}; font-size: 15px; line-height: 1.45">'
         + ust + f'<main style="max-width: 1440px; margin: 0 auto; padding: 28px 32px 56px; box-sizing: border-box; display: flex; flex-direction: column; gap: 22px">' + bas
         + f'<div style="overflow-x: auto; border: 1px solid {C1}; border-radius: 12px; background: rgba(13, 12, 10, 0.72)"><div style="display: grid; {SUTUN}; min-width: 1322px">{grid}</div></div>'
         + lejant + '</main></div>')
dosya = f'''<!doctype html>
<html lang="tr">
<head>
<meta charset="utf-8">
<title>ContentOS pano: videoların durumu</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
<link href="https://fonts.googleapis.com/css2?family=Archivo:wght@400;500;600;700;800&amp;display=swap" rel="stylesheet">
<style>
body{{margin:0;background:#050505}}
a{{color:#D0CACA}}a:hover{{color:#F9F9F9}}
</style>
</helmet>
{govde}
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{{"$preview":{{"width":1440,"height":1200}}}}'>
class Component extends DCLogic {{
renderVals() {{
return {{}};
}}
}}
</script>
</body>
</html>
'''
open(R + 'Main.dc.html', 'w', encoding='utf-8').write(dosya)
print(len(dosya), 'bayt Main.dc.html')
