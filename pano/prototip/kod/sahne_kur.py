#!/usr/bin/env python3
"""Kareler durağı için Kendini Eğit'in sahneleri (ilk 5 dakika, ilk5 v1).

1. Neon sahne motorunu panoya taşır: ../sahne/ke/ (neon.js, terzi.js, anim.js, yazi_duz.js, yazi_ayar.js, sahne betikleri,
   yazı tipleri woff2, zemin). Sayfalar (c1a, c2a, c3a, s5a) bulut yolları yerine göreli yazı tipiyle; metin.js eklenir.
2. Canlı sahnelerde çizilen yazıları toplar (yazilar), duran kareyi çizer (../medya/kare/ke/<id>.jpg).
3. Canlı olmayan öğelerin (dâhiler, haber, siyah ekran, yan metin, alt metin) karesini ilk5 v1'den alır.
4. girdi/kareler_ke.json yazar; veri_kur.py onu Kendini Eğit'in `kareler` alanına koyar.

metin.js: window.METIN = {"ESKİ": "YENİ"} sahne koduna dokunmadan yazıyı değiştirir. Son çizimde ciz_anim.js aynı dosyayı yükler
ve spec.metin'i window.METIN'e verir; panoda görülen ile videoya çizilen aynı olur.
Kullanım: python3 sahne_kur.py <kare_neon klasörü> <font klasörü>"""
import sys, os, json, shutil, subprocess, asyncio, re
K = os.path.dirname(os.path.abspath(__file__))
P = os.path.dirname(K)
NEON, FONT = sys.argv[1], sys.argv[2]
G = os.path.join(K, 'girdi')
OUT = os.path.join(P, 'sahne', 'ke')
KARE = os.path.join(P, 'medya', 'kare', 'ke')
V1 = os.path.join(P, 'medya', 'ke_v1.mp4')
os.makedirs(os.path.join(OUT, 'neon'), exist_ok=True); os.makedirs(os.path.join(OUT, 'font'), exist_ok=True); os.makedirs(KARE, exist_ok=True)

# ---------- 1. motor ----------
for f in ['terzi.js', 'yonler.js', 'anim.js', 'yazi_duz.js', 'yazi_ayar.js', 'c1a.js', 'c2a.js', 'c3a.js', 's5a.js']:
    shutil.copy(os.path.join(NEON, f), os.path.join(OUT, f))
for f in ['ikonlar.js', 'neon.js']:
    shutil.copy(os.path.join(NEON, 'neon', f), os.path.join(OUT, 'neon', f))
for f in os.listdir(FONT):
    if f.endswith('.woff2'):
        shutil.copy(os.path.join(FONT, f), os.path.join(OUT, 'font', f))
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', os.path.join(NEON, 'zemin0.png'), '-q:v', '3', os.path.join(OUT, 'zemin.jpg')], check=True)

METIN = r"""// metin.js — panodan gelen yazı değişikliği (Kareler'de canlı düzenleme, 22 Kasım 2026).
// window.METIN = {"ESKİ": "YENİ"}: sahne koduna dokunmadan yazi, etiketK ve yaziOlc'ye giren metni değiştirir.
// Çizimde görülen yazılar window.METIN_GORULEN'de toplanır. Son çizimde ciz_anim.js spec.metin'i window.METIN'e verir.
(function(){
  window.METIN = window.METIN || {}; window.METIN_GORULEN = new Set();
  const d = m => { if (typeof m !== 'string') return m; window.METIN_GORULEN.add(m); const y = window.METIN[m]; return typeof y === 'string' ? y : m; };
  const _y = yazi, _e = etiketK, _o = typeof yaziOlc === 'function' ? yaziOlc : null;
  yazi = function(ctx, m, ...r){ return _y.call(this, ctx, d(m), ...r); };
  etiketK = function(ctx, m, ...r){ return _e.call(this, ctx, d(m), ...r); };
  if (_o) yaziOlc = function(m, ...r){ return _o.call(this, d(m), ...r); };
})();
"""
open(os.path.join(OUT, 'metin.js'), 'w', encoding='utf-8').write(METIN)

YAZI_TIPI = """@font-face{font-family:'IEB';src:url('font/Inter-ExtraBold.woff2') format('woff2');font-weight:800;}
@font-face{font-family:'IEB';src:url('font/Inter-Bold.woff2') format('woff2');font-weight:700;}
@font-face{font-family:'ANY';src:url('font/Anybody-Ultra900-tr.woff2') format('woff2');font-weight:400;}
@font-face{font-family:'ANE';src:url('font/Anybody-Exp900-tr.woff2') format('woff2');font-weight:400;}
@font-face{font-family:'ARC';src:url('font/Archivo-Expanded850.woff2') format('woff2');font-weight:400;}
@font-face{font-family:'BEB';src:url('font/BebasNeue-Regular.woff2') format('woff2');font-weight:400;}"""
for ad in ['c1a', 'c2a', 'c3a', 's5a']:
    h = open(os.path.join(NEON, ad + '.html'), encoding='utf-8').read()
    h = re.sub(r"(@font-face\{[^}]*\}\s*)+", YAZI_TIPI + '\n', h, count=1)
    assert 'file://' not in h, ad
    h = h.replace('<script src="yazi_ayar.js"></script>', '<script src="yazi_ayar.js"></script><script src="metin.js"></script>')
    assert 'metin.js' in h, ad
    open(os.path.join(OUT, ad + '.html'), 'w', encoding='utf-8').write(h)

# ---------- 2. öğeler ----------
plan = json.load(open(os.path.join(G, 'kurgu_plan.json'), encoding='utf-8'))
siyah = json.load(open(os.path.join(G, 'siyah_kartlar.json'), encoding='utf-8'))
altlar = json.load(open(os.path.join(G, 'isler_alt_ke.json'), encoding='utf-8'))
kel = json.load(open(os.path.join(G, 'v2_kelimeler_0000_0730.json'), encoding='utf-8'))
spec = lambda f: json.load(open(os.path.join(NEON, f), encoding='utf-8'))
AD = {
    'c1a': ('%99', 'Doksan dokuz piyon; biri şaha dönüşür.'), 's_dahiler_a': ('Üç dâhi: Ford', 'Kişi kartları; Ford\'un adı ve notu.'),
    's_dahiler_b': ('Üç dâhi: Disney ve Musk', 'Disney ve Musk kartları yanar, notları gelir.'), 'haber_musk': ('Haber: Musk', 'Forbes Türkiye; ifade fosforla.'),
    's_uyumsuz': ('Uyumsuz, dâhi', 'Dayatılan yoldan ayrılanlar dâhi olur.'), 'siyah1a': ('Siyah ekran 1', 'Videonun tezi, ilk cümle.'),
    'siyah1b': ('Siyah ekran 2', 'Videonun tezi, ikinci cümle.'), 'c2a': ('Beceriler', 'Her beceri söylendiğinde yeni bir dişli zincire geçer.'),
    's_bilesik': ('Bileşik etki', 'Beş dişli birlikte döner; milyonlarca kullanıcı, milyonlarca dolar.'), 's_yarim': ('Yarım kalanlar', 'Kitap ve kurs yarıda kalır.'),
    's_yuzde3': ('%3', 'Yüz kadranın üçü sona varır.'), 'c3a': ('Dakikalar', 'Kadranlar: günde kaç dakika, Instagram ve YouTube.'),
    's_cep': ('Cep', 'Yapay zekâ cebinde; neredeyse bedava.'), 'yan1': ('Yan metin', 'Berk sağa kayar, solda cümle.'),
    's_fermuar': ('Fermuar ve Adım 1', 'Dört adımın haritası, sonra bölüm kartı.'), 'alt1': ('Alt metin 1', 'Cümle sonunda iki satır.'), 'alt2': ('Alt metin 2', 'Cümle sonunda iki satır.'),
}
CANLI = {'c1a': ('c1a', 'c1a.json'), 'c2a': ('c2a', 'c2a.json'), 'c3a': ('c3a', 'c3a.json'), 's_uyumsuz': ('s5a', 's_uyumsuz.json'),
         's_bilesik': ('s5a', 's_bilesik.json'), 's_yarim': ('s5a', 's_yarim.json'), 's_yuzde3': ('s5a', 's_yuzde3.json'),
         's_cep': ('s5a', 's_cep.json'), 's_fermuar': ('s5a', 's_fermuar.json')}
KLIP = {'s_dahiler_a': 's_dahiler_a_kart_v4.json', 's_dahiler_b': 's_dahiler_b_kart_v4.json'}
OLAY_AD = {  # olay anahtarının panoda görünen adı: söylenen kelime
    'kucul': 'Küçülme', 'ayril': 'Ayrılma', 'sen': '«sen»', 'rekabet': '«rekabet»', 'kodlama': '«kodlama»', 'tasarim': '«tasarım»', 'pazarlama': '«pazarlama»',
    'kullanici': '«kullanıcı»', 'business': '«business»', 'adim': 'Adım', 'gunde': '«günde»', 'yapay': '«yapay»', 'ogrenmeye': '«öğrenmeye»', 'kac2': '«kaç»',
    'instagram': '«Instagram»', 'youtube': '«YouTube»', 'cevap': '«cevap»', 'cogu': '«çoğu»', 'dayat': '«dayat»', 'onlar': '«onlar»', 'kendi': '«kendi»',
    'uyumsuz': '«uyumsuz»', 'bugun': '«bugün»', 'dahi': '«dâhi»', 'bilesik': '«bileşik»', 'm1': 'Milyonlarca kullanıcı', 'm2': 'Milyonlarca dolar',
    'kitap': '«kitap»', 'yari1': 'Yarı 1', 'rafa': '«rafa»', 'kurs': '«kurs»', 'yari2': 'Yarı 2', 'kayd': '«kaydol»', 'harvard': '«Harvard»',
    'sonuna': '«sonuna»', 'oran': '«oran»', 'yuzde': '«yüzde»', 'tel': '«telefon»', 'bil': '«bil»', 'artik': '«artık»', 'neredeyse': '«neredeyse»',
    'sistem': '«sistem»', 'dort': '«dört»', 'sec': '«seç»', 'sindir': '«sindir»', 'uygula': '«uygula»', 'ustalas': '«ustalaş»', 'ilk': '«ilk»',
    'sec2': '«seç» 2', 'yani': '«yani»', 'ford': '«Ford»', 'onbes': '«on beş»', 'walt': '«Walt»', 'onalti': '«on altı»', 'elon': '«Elon»', 'on': '«on»', 'oniki': '«on iki»',
}

def kelimeler(t0, t1):
    o = []
    for w in kel:
        b = w.get('bs', w['b'])
        if t0 - 0.05 <= b < t1:
            o.append([w['k'], round(b - t0, 2), round(w.get('ss', w['s']) - t0, 2)])
    return o

ogeler = []
for s in plan['sira'] + [dict(u, tip='alt') for u in plan.get('ust', [])]:
    if s['tip'] == 'berk':
        continue
    i = s['id']; f0, f1 = s['f0'], s['f1']
    ad, satir = AD.get(i, (i, ''))
    o = {'id': i, 'ad': ad, 'satir': satir, 'f0': f0, 'f1': f1, 'tur': {'sahne': 'animasyon'}.get(s['tip'], s['tip'])}
    if i in CANLI:
        js, sf = CANLI[i]; sp = spec(sf)
        sp.pop('yazi', None)
        o.update({'canli': True, 'js': js, 'specDosya': sf, 'spec': sp, 't0': round(sp['kaynak_t0'], 2),
                  'olayAd': {k: OLAY_AD.get(k, k) for k in sp.get('olay', {})}, 'kelimeler': kelimeler(sp['kaynak_t0'], sp['kaynak_t0'] + sp['sure'])})
    else:
        o.update({'canli': False, 't0': round(f0 / 25, 2)})
        o['kelimeler'] = kelimeler(f0 / 25, f1 / 25)
        if i in KLIP:
            sp = spec(KLIP[i]); o['specDosya'] = KLIP[i]; o['olay'] = sp['olay']; o['olayAd'] = {k: OLAY_AD.get(k, k) for k in sp['olay']}
            o['yazilar'] = ['HENRY FORD', '15 YAŞINDA', 'OKULU BIRAKTI'] if i.endswith('_a') else ['WALT DISNEY', '16’SINDA', 'OKULU BIRAKTI', 'ELON MUSK', '10 YAŞINDA KOD', '12’SİNDE İLK OYUN']
        elif i.startswith('siyah'):
            k = next(x for x in siyah if x['ad'] == 'ke_s1' + i[-1]); o['satirlar'] = k['satirlar']
        elif i.startswith('alt'):
            k = next(x for x in altlar if x['id'] == i); o['satirlar'] = k['spec']['satirlar']
        elif i == 'yan1':
            o['satirlar'] = ['Önüne hangi engel çıkarsa çıksın:', '“Bunu birkaç haftada öğrenirim.”']
        elif i == 'haber_musk':
            o['satirlar'] = ['Dünyanın en zengin insanı']
    ogeler.append(o)
ogeler.sort(key=lambda o: o['f0'])

# ---------- 3. çizim: yazılar ve duran kareler ----------
from playwright.async_api import async_playwright
KARE_T = {'c1a': 0.82, 'c2a': 0.9, 'c3a': 0.86, 's_uyumsuz': 0.93, 's_bilesik': 0.8, 's_yarim': 0.8, 's_yuzde3': 0.9, 's_cep': 0.88, 's_fermuar': 0.6}

async def ciz():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--allow-file-access-from-files', '--force-color-profile=srgb'])
        for o in ogeler:
            if not o['canli']:
                continue
            pg = await b.new_page(viewport={'width': 1920, 'height': 1080})
            hata = []
            pg.on('pageerror', lambda e: hata.append(str(e)))
            await pg.goto('file://' + os.path.join(OUT, o['js'] + '.html'))
            await pg.evaluate('document.fonts.ready'); await pg.evaluate('fontHazir()')
            await pg.evaluate("async s => { window.METIN = {}; if (window.yaziAyar) await window.yaziAyar(s.yazi); window.kur(s); }", o['spec'])
            n = int(o['spec']['sure'] * 10)
            for f in range(n + 1):
                await pg.evaluate('t => window.ciz(t)', f / 10)
            gor = await pg.evaluate('Array.from(window.METIN_GORULEN)')
            o['yazilar'] = [y for y in gor if len(y.strip()) >= 2 and re.search(r'[A-Za-zÇĞİÖŞÜçğıöşüÂâ]', y)]
            t = round(o['spec']['sure'] * KARE_T.get(o['id'], 0.85), 2)
            await pg.evaluate("() => { document.body.style.background = 'url(zemin.jpg)'; }")
            await pg.evaluate('t => window.ciz(t)', t)
            png = os.path.join(KARE, o['id'] + '.png')
            await pg.screenshot(path=png)
            subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', png, '-vf', 'scale=640:360', '-q:v', '4', png[:-4] + '.jpg'], check=True); os.remove(png)
            o['kare'] = f'medya/kare/ke/{o["id"]}.jpg'
            if hata:
                print('  HATA', o['id'], hata[:2])
            print(o['id'], 'yazı', len(o['yazilar']), o['yazilar'][:6])
            await pg.close()
        await b.close()
asyncio.run(ciz())

for o in ogeler:
    if o['canli']:
        continue
    t = (o['f0'] + (o['f1'] - o['f0']) * 0.6) / 25
    j = os.path.join(KARE, o['id'] + '.jpg')
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', f'{t:.2f}', '-i', V1, '-frames:v', '1', '-vf', 'scale=640:360', '-q:v', '4', j], check=True)
    o['kare'] = f'medya/kare/ke/{o["id"]}.jpg'

json.dump(ogeler, open(os.path.join(G, 'kareler_ke.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('öğe', len(ogeler), 'canlı', sum(o['canli'] for o in ogeler), '→ girdi/kareler_ke.json')
