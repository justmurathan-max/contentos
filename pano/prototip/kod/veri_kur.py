#!/usr/bin/env python3
"""ContentOS pano verisi: videolar ve shortlar (taban), tarzlar, marka, KE kesim önerisi,
KE harita türleri, Ajan muadil sesleri. Çıktı: ../veri.json (sablon.html'e gömülür).
Canlı durum db'de (videolar); buradaki değerler yalnız taban ve yedek."""
import json, re, os

K = os.path.dirname(os.path.abspath(__file__))
G = os.path.join(K, 'girdi')

def dk(s):
    s = max(0, int(round(s)))
    return f"{s // 60}:{s % 60:02d}"

# ---------- Kendini Eğit: kısaltma önerisi ----------
dokum = json.load(open(os.path.join(G, 'v2_dokum_tam.json')))
seg = dokum['segmentler']
SURE = round(dokum['sure'], 2)
I0 = 65  # ilk 5 dakika (0:00-4:58,7) Önizleme'de; öneri 4:59'dan başlar

def bas(s):
    return s['kelimeler'][0]['b'] if s.get('kelimeler') else s['b']

KESIM = [
    (71, 73, "Ek örnek; okulun yöntemi bir önceki cümlede anlatıldı."),
    (78, 80, "Önceki cümleyi tekrar ediyor: sabah hemen kullanırsın."),
    (120, 121, "Ek örnek; «İyi bir danışman önce seni tanır» tek başına yetiyor."),
    (162, 165, "Promptta okunan soru; 10:38'de yeniden vurgulanıyor."),
    (166, 171, "Yan ipucu (çoktan seçmeli sorular); akış onsuz da tamam."),
    (191, 193, "Ara cümle; sonraki geçiş aynı yere bağlıyor."),
    (205, 206, "Benzetme; önceki iki cümle aynı şeyi söylüyor."),
    (224, 228, "Kişisel örnek (Notion, ikinci beyin); üçüncü alışkanlık onsuz da anlaşılıyor."),
    (233, 241, "Odak ve telefon öğüdü; adımın maddesi değil."),
    (296, 299, "İkinci örnek (Steve Jobs); Buffett örneği yetiyor."),
    (328, 329, "Az önceki «bu bir yanılgı» cümlesinin tekrarı."),
    (382, 383, "Ek fikir; fermuar örneğine bağlanmıyor."),
    (419, 428, "İki yoldan ilki (paylaş). Kalan cümle: «Anlatacağın biri yoksa yapay zekâya anlatabilirsin.»"),
    (444, 460, "İkinci yön (o seni sınasın); anlatma adımı onsuz da tamam."),
    (485, 485, "Takılma: cümle iki kez okunmuş."),
    (490, 492, "Yarım kalan düşünce."),
]
kesimler = []
for no, (i0, i1, neden) in enumerate(KESIM, 1):
    a, b = bas(seg[i0]), bas(seg[i1 + 1])
    kesimler.append({"no": no, "i0": i0, "i1": i1, "a": round(a, 2), "b": round(b, 2), "neden": neden})

BOLUM = {65: "Adım 1, Seç (devamı)", 197: "Adım 2, Sindir", 327: "Adım 3, Uygula", 465: "Adım 4, Ustalaş", 516: "Kapanış"}
kesim = {
    "oneri": "oneri1", "tarih": "2026-11-22", "sure": SURE, "i0": I0, "ilk5": 298.7,
    "ses": "medya/ke_ses.mp3",
    "seg": [[round(s['b'], 2), round(s['s'], 2), s['metin'].strip()] for s in seg[I0:]],
    "bolumler": [{"i": i, "ad": ad} for i, ad in BOLUM.items()],
    "kesimler": kesimler,
}

# ---------- Kendini Eğit: harita türleri (ilk 5 dk, yeni sıra) ----------
kelime = [w for s in seg[:I0 + 2] for w in (s.get('kelimeler') or [])]

def soylenen(t0, t1):
    ws = [w['k'] for w in kelime if w['b'] >= t0 - 0.25 and w['b'] < t1 + 0.1]
    return ' '.join(ws).strip()

HARITA = [
    {"id": "yapi", "ad": "Yapı", "onay": "20 Kas", "yer": [[272.75, 280.37, "Fermuar haritası"], [280.37, 284.48, "Bölüm kartı, Adım 1: Seç"]]},
    {"id": "haber", "ad": "Haberler", "onay": "20 Kas", "yer": [[64.6, 71.2, "Forbes Türkiye: «Dünyanın en zengin insanı»"]]},
    {"id": "siyah", "ad": "Siyah ekran", "onay": "20 Kas", "yer": [[105.69, 115.36, "Çünkü artık sorun bilgiye ulaşmak değil. Sorun, o bilgiyi bir beceriye ve execution’a, yani uygulamaya çevirmek."]]},
    {"id": "yan", "ad": "Yan metin", "onay": "20 Kas", "yer": [[262.4, 268.79, "Önüne hangi engel çıkarsa çıksın: “Bunu birkaç haftada öğrenirim.”"]]},
    {"id": "alt", "ad": "Alt metin", "onay": "20 Kas", "yer": [[126.82, 130.6, "Kazananlarla kaybedenleri ayıracak şey de bu"], [236.0, 239.92, "Sorun sende de değil, sana öğretilen yöntemlerde"]]},
    {"id": "animasyon", "ad": "Animasyon", "onay": "20 Kas", "yer": [
        [16.45, 23.84, "%99"], [27.89, 39.23, "Üç dâhi: Ford"], [51.56, 64.6, "Üç dâhi: Disney ve Musk"],
        [73.2, 83.68, "Uyumsuz, dâhi"], [148.79, 161.55, "Beceriler"], [170.41, 181.68, "Bileşik etki"],
        [203.71, 211.51, "Yarım kalanlar"], [216.99, 223.56, "%3"], [223.56, 231.54, "Dakikalar"], [245.42, 255.06, "Cep"]]},
    {"id": "kayit", "ad": "Ekran kaydı ve B-roll", "onay": "20 Kas", "stil": "eksik", "yer": [
        [43.96, 47.69, "Saat mekanizması, karar sende"], [137.56, 145.72, "Berk'in arşivi, malzeme bekleniyor"]]},
    {"id": "zoom", "ad": "Anlık zoom", "bilgi": True, "stil": "soluk", "yer": [
        [132.65, 137.09, "Anlık zoom"], [191.0, 198.09, "Anlık zoom"], [295.0, 298.7, "Anlık zoom"]]},
]

# ---------- Ajan: muadil sesler ----------
html = open(os.path.join(G, 'muadil_index.html'), encoding='utf-8').read()
m = re.search(r'const VERI=(\[.*?\]);\s*\n', html, re.S)
muadil = json.loads(m.group(1))
GRUP = {"genel": "Animasyon ve geçiş", "haber": "Haber", "agent": "AGENT", "siyah": "Siyah ekran"}
def dosya(o):
    return ('ses/ajan/' + o['dosya'].split('/')[-1]) if o.get('kaynak') == 'Epidemic' else None
sesler = []
for g in muadil:
    sesler.append({
        "k": g['k'], "ad": g['baslik'], "yer": g['yer'], "n": g['n'], "grup": g['grup'],
        "mevcut": [{"ad": s['ad'], "kaynak": s['kaynak'], "dosya": dosya(s)} for s in g['secili']],
        "aday": [{"ad": a['ad'], "kaynak": a['kaynak'], "benzerlik": a.get('benzerlik'), "dosya": dosya(a), "not": a.get('not')} for a in g['aday']],
    })
ses = {"gruplar": GRUP, "eskiSayfa": "https://claude.ai/artifact/D3spCN2Pdg48uWEhB8kEJ1", "turler": sesler}
kopyalanacak = sorted({o['dosya'] for g in muadil for o in g['secili'] + g['aday'] if o.get('kaynak') == 'Epidemic'})

# ---------- videolar (taban) ----------
# akis: şu anki durağın anahtarı. Uzun videoda duraklar: ham, kesim, harita, kareler, onizleme, video, ses, yayin.
eski = {x['id']: x for x in json.load(open(os.path.join(G, 'eski_veri.json')))}
ke, aj, s11 = eski['kendini-egit'], eski['ajan'], eski['short-11']
videolar = [
    {"id": "kendini-egit", "sira": 1, "ad": "Kendini Eğit", "thumb": "medya/ke.jpg", "kapak": "medya/ke_kapak.jpg", "sure": "28:23",
     "akis": "onizleme", "sende": ["kesim", "onizleme"], "varsayilan": "onizleme", "haritaSure": 298.72,
     "duraklar": {
         "kesim": {"tip": "kesim", "surum": "Öneri 1", "surumId": "oneri1", "onay": "kendini-egit__kesim__oneri1"},
         "harita": {"tip": "oynatici", "src": "medya/ke_v2_kaynak.mp4", "surum": "İlk 5 dk", "surumId": "v3", "turler": True},
         "onizleme": {"tip": "oynatici", "src": ke['src'], "surum": "v1", "surumId": "v1", "onceki": ke['onceki'],
                      "degisen": ke['degisen'], "eksik": ke['eksik'], "turler": True, "onay": "kendini-egit__onizleme__v1"},
     },
     "harita": HARITA, "kesim": kesim},
    {"id": "ajan", "sira": 2, "ad": "Ajan", "thumb": "medya/ajan.jpg", "kapak": "medya/ajan_kapak.jpg", "sure": "28:54",
     "akis": "video", "sende": ["video", "ses"], "varsayilan": "video",
     "duraklar": {
         "video": {"tip": "oynatici", "src": aj['src'], "surum": "v17", "surumId": "v17", "ek": aj['ek'], "eksik": aj['eksik'], "onay": "ajan__video__v17"},
         "ses": {"tip": "ses", "surum": "Muadil", "surumId": "muadil", "onay": "ajan__ses__muadil"},
     },
     "ses": ses},
]

# ---------- Kendini Eğit: Kareler (sahne_kur.py çıktısı; canlı sahneler ../sahne/ke/) ----------
kp = os.path.join(G, 'kareler_ke.json')
if os.path.exists(kp):
    kar = json.load(open(kp, encoding='utf-8'))
    KARE_T = {'c1a': 0.82, 'c2a': 0.9, 'c3a': 0.86, 's_uyumsuz': 0.93, 's_bilesik': 0.8, 's_yarim': 0.8, 's_yuzde3': 0.9, 's_cep': 0.88, 's_fermuar': 0.6}
    for o in kar:  # veritabanı iç içe dizi tutmaz: kelimeler {k, b, s}
        o['kareT'] = round(o['spec']['sure'] * KARE_T.get(o['id'], 0.85), 2) if o.get('canli') else round((o['f1'] - o['f0']) / 25 * 0.6, 2)
        o['kelimeler'] = [{'k': w[0], 'b': w[1], 's': w[2]} for w in o.get('kelimeler', [])]
    ke_v = next(v for v in videolar if v['id'] == 'kendini-egit')
    ke_v['kareler'] = kar
    # 23 Kas: kitle çizilen sahnelerden alt metin ve siyah ekran panoda canlı (sahne/kit/alt.html, siyah.html)
    alt_is = {x['id']: x for x in json.load(open(os.path.join(G, 'isler_alt_ke.json'), encoding='utf-8'))}
    for o in kar:
        if o['id'] in alt_is:
            sp = alt_is[o['id']]['spec']
            o.update({'canli': True, 'kit': 'alt', 'js': 'alt', 'sayfa': 'sahne/kit/alt.html', 'specDosya': 'isler_alt_ke.json',
                      'spec': {'sure': round((o['f1'] - o['f0']) / 25, 2), 'olay': {'bas': round(sp['zaman'][0][0] + 0.05, 3), 'son': round(sp['cikis'] - 0.5, 3)},
                               'satirlar': o['satirlar'], 'zemin': f"../ke/{o['id']}_zemin.mp4"},
                      'olayAd': {'bas': 'Cümle başı', 'son': 'Cümle sonu'}})
        elif o['id'] in ('siyah1a', 'siyah1b'):
            ks = json.load(open(os.path.join(G, 'ke_s' + o['id'][-2:] + '.json'), encoding='utf-8'))
            o.update({'canli': True, 'kit': 'siyah', 'js': 'siyah', 'sayfa': 'sahne/kit/siyah.html', 'specDosya': 'ke_s' + o['id'][-2:] + '.json',
                      'spec': {'sure': round(ks['sure'] / ks['fps'], 2), 'olay': {'son': ks['_son']}, 'satirlar': ks['satirlar'], 'taban': ks},
                      'olayAd': {'son': 'Konuşmanın sonu'}})
    ke_v['duraklar']['kareler'] = {"tip": "kareler", "src": "medya/ke_v1.mp4", "ses": "medya/ke_ses.mp3", "surum": "İlk 5 dk, v1", "surumId": "v1"}

# ---------- Kendini Eğit: Harita (script üstünde öğeler; harita_ilk5_v3 ve kelime zamanları) ----------
hp, kp2 = os.path.join(G, 'harita_ilk5_v3.json'), os.path.join(G, 'v2_kelimeler_0000_0730.json')
if os.path.exists(hp) and os.path.exists(kp2):
    hj, kw = json.load(open(hp, encoding='utf-8')), json.load(open(kp2, encoding='utf-8'))
    T1 = hj['kapsam']['t1']
    hkel = [{'k': w['k'], 'b': round(w.get('bs', w['b']), 2)} for w in kw if w.get('bs', w['b']) < T1 + 0.2]
    TUR = {'animasyon': 'animasyon', 'haber': 'haber', 'siyah': 'siyah', 'alt': 'alt', 'yan': 'yan', 'zoom': 'zoom',
           'broll': 'kayit', 'arsiv': 'kayit', 'harita': 'yapi', 'bolum': 'yapi'}
    ke_v = next(v for v in videolar if v['id'] == 'kendini-egit')
    kar = ke_v.get('kareler', [])
    def kare_bul(t0, t1):
        en, eo = 0, None
        for o in kar:
            ov = min(o['f1'] / 25, t1) - max(o['f0'] / 25, t0)
            if ov > en:
                en, eo = ov, o
        return eo if eo and en > 0.4 * (t1 - t0) else None
    hog = []
    for o in hj['ogeler']:
        tur = TUR.get(o['tip'], o['tip'])
        k = kare_bul(o['t0'], o['t1']) if tur not in ('zoom', 'kayit') else None
        assert hkel[o['k0']]['k'].strip('«».,') .startswith(o['ilk_kelime'].strip('«».,')[:3]), (o['id'], hkel[o['k0']]['k'], o['ilk_kelime'])
        hog.append({'id': o['id'], 'no': o['no'], 'tur': tur, 'tip': o['tip'], 'k0': o['k0'], 'k1': o['k1'], 't0': o['t0'], 't1': o['t1'],
                    'ekran': o.get('ekran') or [], 'ne': k['satir'] if (k and o['tip'] == 'animasyon') else o.get('ne', ''),
                    'kare': k['id'] if k else None, 'ad': k['ad'] if (k and o['tip'] == 'animasyon') else None})
    ke_v['haritaMetin'] = {'kelimeler': hkel, 'bolumler': hj['bolumler'], 'ogeler': hog, 'sayim': hj.get('sayim'), 'yon': hj.get('tasarim_yonu')}
    ke_v['duraklar']['harita'] = {"tip": "harita", "src": "medya/ke_v2_kaynak.mp4", "surum": "İlk 5 dk", "surumId": "v3"}
    print('harita öğe', len(hog), 'kelime', len(hkel))

# ---------- shortlar (Ajan videosundan): Kesit, Tarz, Pilot, Short ----------
TARZLAR = [
    {"id": "t1", "ad": "Tarz 1", "alt": "Reklam dili", "satir": "Koyu oda, büyük altyazı, vurgu yazıları ve ikon kartları. FounderOS reklamlarının dili.",
     "ornek": "medya/s01.mp4", "poster": "medya/s01_kart.jpg", "ornekAd": "Short 01"},
    {"id": "t2", "ad": "Tarz 2", "alt": "Split screen", "satir": "Baştan sona üstte motion paneli, altta Berk; Berk'in başı panelin önünde.",
     "ornek": "medya/t2_onizleme.mp4", "poster": "medya/t2_kart.jpg", "ornekAd": "Short 04 kesitinden önizleme", "onay": "tarz2__onizleme__5kas"},
    {"id": "t3", "ad": "Tarz 3", "alt": "Hook'ta Berk", "satir": "Berk yalnız girişte görünür, sonra video akan motion olarak sürer. Ses efekti ve müzik yok.",
     "ornek": "medya/s11.mp4", "poster": "medya/s11_kart.jpg", "ornekAd": "Short 11"},
]
# öneriler Claude'un [V]; art arda aynı tarz yok, üç tarz ikişer
KESITLER = [
    ("02", "Yüz adımlık akış da kursan o hâlâ otomasyon", 48, "t2", "Akış ve adım anlatımı; üstteki panel adımları gösterir."),
    ("03", "Yapay zekâ işimi elimden alır mı", 33, "t1", "Duygusal bir soru; Berk'in yüzü ve büyük altyazı taşır."),
    ("04", "80 kişilik ekip yönettim, şimdi ajanlarla çalışıyorum", 53, "t2", "Tarz 2 önizlemesi bu kesitten; panel hazır."),
    ("06", "Bitmiş halini göremiyorsan ajan da oraya varamaz", 46, "t3", "Güçlü ilk cümle hook olur; gerisi tek bir resim olarak akar."),
    ("12", "Ajanın önüne her şeyi yığma (context rot)", 47, "t1", "Tek bir uyarı; vurgu yazıları ve ikon kartları yeter."),
    ("13", "Her işe en büyük modeli takma", 54, "t3", "Model merdiveni motion olarak akar; girişte Berk."),
]
SIRA = ["01", "02", "03", "04", "06", "11", "12", "13"]
shorts = [
    {"id": "short-01", "sira": 1, "no": "01", "ad": "Short 01", "alt": "Prompt yazmak artık fark yaratmıyor", "dikey": True, "ana": "ajan", "kaynak": "Ajan",
     "thumb": "medya/s01.jpg", "kapak": "medya/s01_kart.jpg", "klip": "medya/s01.mp4", "sure": "45 sn", "akis": "short", "bitti": True, "sende": [], "varsayilan": "short",
     "duraklar": {"tarz": {"tip": "tarz", "secili": "t1", "tarih": "28 Eki"},
                  "short": {"tip": "oynatici", "src": "medya/s01.mp4", "surum": "28 Eki", "surumId": "28eki"}}},
    {"id": "short-11", "sira": 6, "no": "11", "ad": "Short 11", "alt": "Bir ajanı ajan yapan dört şey (4A)", "dikey": True, "ana": "ajan", "kaynak": "Ajan",
     "thumb": "medya/s11.jpg", "kapak": "medya/s11_kart.jpg", "klip": "medya/s11.mp4", "sure": "60 sn", "akis": "short", "sende": ["short"], "varsayilan": "short",
     "duraklar": {"tarz": {"tip": "tarz", "secili": "t3"},
                  "short": {"tip": "oynatici", "src": s11['src'], "surum": "21 Kas", "surumId": "21kas", "onceki": s11['onceki'], "onay": "short-11__short__21kas"}}},
]
for no, baslik, sn, oneri, neden in KESITLER:
    shorts.append({"id": f"short-{no}", "sira": SIRA.index(no) + 1, "no": no, "ad": f"Short {no}", "alt": baslik, "dikey": True, "ana": "ajan", "kaynak": "Ajan",
                   "thumb": f"medya/kesit/k{no}.jpg", "kapak": f"medya/kesit/k{no}.jpg", "klip": f"medya/kesit/k{no}.mp4",
                   "sure": f"{sn} sn", "akis": "tarz", "sende": ["tarz"], "varsayilan": "tarz",
                   "duraklar": {"kesit": {"tip": "oynatici", "src": f"medya/kesit/k{no}.mp4", "surum": "Ham kesit", "surumId": "kesit",
                                          "ek": "Ajan'ın ham çekiminden, kesitin başından; kesilmiş hali değil"},
                                "tarz": {"tip": "tarz", "oneri": oneri, "neden": neden, "surum": "Öneri", "surumId": "oneri1", "onay": f"short-{no}__tarz__oneri1"}}})
videolar += sorted(shorts, key=lambda x: x["sira"])

# ---------- 23 Kas: zaman çizgisi (şerit), bütün Ajan v17, kesit ekranı, yayın (izleyici tutma) ----------
FPS = 25
def serit_ke(ke_v):
    P = json.load(open(os.path.join(G, 'kurgu_plan_ke.json'), encoding='utf-8'))
    kar = {o['id']: o for o in ke_v.get('kareler', [])}
    TIP = {'sahne': 'animasyon', 'haber': 'haber', 'siyah': 'siyah', 'yan': 'yan'}
    sn = lambda f: round(f / FPS, 2)
    berk, tam, ust, zoom = [], [], [], []
    for s_ in P['sira']:
        if s_['tip'] == 'berk':
            berk.append({'a': sn(s_['f0']), 'b': sn(s_['f1']), 'ad': 'Berk', 'tur': 'berk'})
        else:
            k = kar.get(s_['id'])
            tam.append({'a': sn(s_['f0']), 'b': sn(s_['f1']), 'ad': k['ad'] if k else s_['id'], 'tur': TIP.get(s_['tip'], s_['tip']), 'kare': s_['id'] if k else None})
    for u in P.get('ust', []):
        k = kar.get(u['id'])
        ust.append({'a': sn(u['f0']), 'b': sn(u['f1']), 'ad': k['ad'] if k else u['id'], 'tur': 'alt', 'kare': u['id'] if k else None})
    for z0, z1 in P.get('zoom', []):
        zoom.append({'a': sn(z0), 'b': sn(z1), 'ad': 'Anlık zoom', 'tur': 'zoom'})
    return {'sure': sn(P['kare']), 'katmanlar': [
        {'id': 'berk', 'ad': 'Berk', 'ogeler': berk, 'isaretler': [{'t': sn(f), 'ad': 'Kaynakta kesim'} for f in P.get('kaynak_kesimleri', [])]},
        {'id': 'tam', 'ad': 'Tam ekran', 'ogeler': tam},
        {'id': 'ust', 'ad': 'Alt metin', 'ogeler': ust},
        {'id': 'zoom', 'ad': 'Zoom', 'ogeler': zoom}]}

AJ_AD = {'giris': ('Açılış', 'yapi'), 'ss': ('Görüntü', 'kayit'), 'sr': ('Ekran kaydı', 'kayit'), 'haber': ('Haber', 'haber'), 'webrazzi': ('Haber: Webrazzi', 'haber'),
         'agent': ('AGENT haritası', 'yapi'), 'siyah': ('Siyah ekran', 'siyah'), 'anim': ('Animasyon', 'animasyon'), 'yan': ('Yan metin', 'yan'), 'alt': ('Alt metin', 'alt')}
HABER_AD = {'euronews': 'Euronews', 'para': 'Para', 'gizli': 'Webtekno', 'wef': 'CNBC-e, WEF'}
OZEL_AD = {'insan_ajan': 'İnsan · Ajan', 'app_v23': 'Uygulamalar', 'seksen_v23': '%80', 'camasir28': 'Çamaşır', 'yuz28': 'Yüz', 'dag_p1': 'Dağ', 'tablo': 'Tablo',
           'kayit': 'Kayıt', 'masa1': 'Masa 1', 'masa2': 'Masa 2', 'masa3': 'Masa 3', 'sr_yonetici': 'Ekran kaydı: yönetici'}
def ajan_ad(i):
    if i in OZEL_AD:
        return OZEL_AD[i], ('kayit' if i.startswith('sr') else 'animasyon')
    for on, (ad, tur) in AJ_AD.items():
        if i.startswith(on):
            ek = i[len(on):].strip('_')
            if on == 'haber':
                return 'Haber: ' + HABER_AD.get(ek, ek.title()), tur
            if on in ('ss', 'sr'):
                return f"{ad} {on.upper()}-{ek.upper()}", tur
            if on == 'agent':
                return ad + ({'vaat': ', vaat', 'ilk': ', A', 'son': ', kapanış'}.get(ek, ', ' + ek.upper()) if ek else ''), tur
            if on == 'giris':
                return ad, tur
            if on == 'yan':
                k = ek.split('_')[0]
                return 'Yan metin ' + {'4a': '4A', '3t': '3T', '3y': '3 yol'}.get(k, k.upper()), tur
            if not ek:
                return ad, tur
            n = re.sub(r'^0+', '', ek.split('_')[0]) or ek
            return f"{ad} {n}", tur
    return i, 'animasyon'

KAT_AD = {'donus': "Berk'e dönüş", 'gecis': 'Geçiş', 'madde': 'Madde', 'haber': 'Haber', 'ortam': 'Ortam', 'agent': 'AGENT', 'uyum': 'Uyum', 'yan': 'Yan metin',
          'kart': 'Kart', 'sonuc': 'Sonuç', 'kamera': 'Kamera', 'sorun': 'Sorun', 'birlesme': 'Birleşme', 'isik': 'Işık', 'seviye': 'Seviye', 'one': 'Öne çıkma',
          'mekanik': 'Mekanik', 'kelime': 'Kelime', 'soz': 'Söz'}
def serit_ajan():
    P = json.load(open(os.path.join(G, 'ajan_v17_plan.json'), encoding='utf-8'))
    O = json.load(open(os.path.join(G, 'ajan_olaylar_v15.json'), encoding='utf-8'))
    K = sorted(P['kesim'])
    def c(f):
        o = f
        for a, b in K:
            if f >= b: o -= b - a
            elif f > a: o -= f - a
        return o
    T = round(O['sure'], 2)
    tam = []
    for s_ in P['tam']:
        a, b = round(c(s_['f0']) / FPS, 2), round(c(s_['f1']) / FPS, 2)
        if b - a < 0.1: continue
        ad, tur = ajan_ad(s_['id']); tam.append({'a': a, 'b': b, 'ad': ad, 'tur': tur})
    tam.sort(key=lambda x: x['a'])
    berk, t0 = [], 0.0
    for x in tam:
        if x['a'] - t0 > 0.1: berk.append({'a': round(t0, 2), 'b': x['a'], 'ad': 'Berk', 'tur': 'berk'})
        t0 = max(t0, x['b'])
    if T - t0 > 0.1: berk.append({'a': round(t0, 2), 'b': T, 'ad': 'Berk', 'tur': 'berk'})
    ust = []
    for u in P['ust']:
        a, b = round(c(u['f0']) / FPS, 2), round(c(u['f1']) / FPS, 2)
        if b - a < 0.1 or a >= T: continue
        ad, tur = ajan_ad(u['id']); ust.append({'a': a, 'b': min(b, T), 'ad': ad, 'tur': tur})
    ust.sort(key=lambda x: x['a'])
    ef = [{'t': round(o['t'], 2), 'ad': (o.get('etiket') or KAT_AD.get(o.get('kat'), o.get('kat') or 'Efekt')), 'kat': KAT_AD.get(o.get('kat'), o.get('kat') or '')}
          for o in O['olaylar'] if o.get('t') is not None and 0 <= o['t'] <= T]
    return {'sure': T, 'katmanlar': [
        {'id': 'berk', 'ad': 'Berk', 'ogeler': berk},
        {'id': 'tam', 'ad': 'Tam ekran', 'ogeler': tam},
        {'id': 'ust', 'ad': 'Yan ve alt metin', 'ogeler': ust},
        {'id': 'efekt', 'ad': 'Efekt', 'ogeler': [], 'isaretler': ef}]}

ke_v = next(v for v in videolar if v['id'] == 'kendini-egit')
ke_v['duraklar']['onizleme']['serit'] = serit_ke(ke_v)
aj_v = next(v for v in videolar if v['id'] == 'ajan')
d = aj_v['duraklar']['video']
d.update({'src': 'medya/v17/v17_00.mp4', 'parcalar': [f'medya/v17/v17_{i:02d}.mp4' for i in range(10)], 'parcaUz': 180, 'toplam': 1734.24,
          'degisen': [[0, 6.28]], 'ek': 'Bütün video; v17\'de değişen yer başta (Yalnız değişenler)',
          'dinle': {'tam': 'medya/ses/ajan_ses_tam.mp4', 'muziksiz': 'medya/ses/ajan_ses_muziksiz.mp4', 'konusma': 'medya/ses/ajan_ses_konusma.mp4'},
          'serit': serit_ajan()})
# kesit ekranı: Ajan Renkli V2'nin dökümü (TurboScribe SRT, kelime zamanı karakter oranıyla) ve 9:16 vekil (orta kırpım, 180 sn'lik parçalar)
dj = json.load(open(os.path.join(G, 'ajan_dokum.json'), encoding='utf-8'))
aj_v['dokum'] = [[w['k'], w['b'], w['s']] for w in dj['kelimeler']]
aj_v['vekil916'] = {'parcalar': [f'medya/a916/a916_{i:02d}.mp4' for i in range(11)], 'uz': 180, 'sure': 1901.76}
KESIT_BAS = {'02': (298.9, 56), '03': (1764.3, 40), '04': (57.2, 62), '06': (586.4, 56), '12': (965.0, 56), '13': (1417.9, 64)}
for v_ in videolar:
    no = v_.get('no')
    if v_.get('ana') == 'ajan' and no in KESIT_BAS and 'kesit' in v_['duraklar']:
        b0, L = KESIT_BAS[no]
        v_['duraklar']['kesit'].update({'tip': 'kesit', 'bas': b0, 'son': round(b0 + L, 2)})
for v_ in (ke_v, aj_v):
    v_['duraklar'].setdefault('yayin', {'tip': 'yayin', 'surum': 'Yayından sonra', 'surumId': 'yayin', 'eksik': [{'id': 'tutma', 'ad': 'İzleyici tutma: Studio grafiği ya da dosyası'}]})
print('şerit KE', [len(k['ogeler']) for k in ke_v['duraklar']['onizleme']['serit']['katmanlar']],
      'Ajan', [len(k['ogeler']) + len(k.get('isaretler', [])) for k in d['serit']['katmanlar']], 'döküm', len(aj_v['dokum']))


M = 'medya/marka/'
marka = [
    {"id": "siyah", "ad": "Siyah ekran cümlesi", "satir": "En önemli birkaç cümle; yazı sabit hızla akar.", "kaynak": "Ajan, 3:51"},
    {"id": "alinti", "ad": "Alıntı kartı", "satir": "Ünlü kişi ve sözü; siyah-beyaz portre, künyeli.", "kaynak": "Kit örneği"},
    {"id": "alt", "ad": "Alt metin", "satir": "Önemli cümlenin sonu; iki satır büyük harf.", "kaynak": "Ajan, 1:44"},
    {"id": "yanliste", "ad": "Yan metin, liste", "satir": "Sayılan maddeler; her madde kendi kelimesinde gelir.", "kaynak": "Ajan, 2:39"},
    {"id": "yancumle", "ad": "Yan metin, cümle", "satir": "Seyrek; solda koyu panel, yazı harf harf.", "kaynak": "Kit örneği"},
    {"id": "haber", "ad": "Haber kartı", "satir": "Türkçe kaynak; ifade söylendiği anda fosfor.", "kaynak": "Ajan, 1:22"},
    {"id": "zoom", "ad": "Anlık zoom", "satir": "Yalnız önemli cümlede; ilk kelimede girer, cümle bitince çıkar.", "kaynak": "Ajan, 5:21"},
    {"id": "kayit", "ad": "Ekran kaydı", "satir": "Anlatıma oturur; kişisel bilgi kadraja girmez.", "kaynak": "Ajan, 6:24"},
    {"id": "tutucu", "ad": "Yer tutucu", "satir": "Malzeme gelmeden: ne lazım ve videodaki zamanı.", "kaynak": "Ajan, 25:54"},
    {"id": "ikon", "ad": "İkon", "satir": "Kütüphaneden; gümüş ve kırmızı, hafif süzülür.", "kaynak": "Kit örneği"},
    {"id": "neon", "ad": "Neon ışık", "satir": "Sahne videoya özgü; renk ve ışık hep aynı.", "kaynak": "Kendini Eğit, 0:16"},
]
for x in marka:
    x["klip"], x["kare"] = M + x["id"] + ".mp4", M + x["id"] + ".jpg"

veri = {"videolar": videolar, "marka": marka, "tarzlar": TARZLAR}
import veri_shorts
veri_shorts.ekle(veri)  # Shorts bölümü: KE kesit adayları, dökümü ve 9:16 vekili (23 Kas)
json.dump(veri, open(os.path.join(K, '..', 'veri.json'), 'w'), ensure_ascii=False, separators=(',', ':'))
json.dump(kopyalanacak, open(os.path.join(K, 'kopyalanacak_sesler.json'), 'w'))

top = sum(k['b'] - k['a'] for k in kesimler)
print('kesim', len(kesimler), 'öneri, toplam', round(top, 1), 'sn,', dk(SURE), '->', dk(SURE - top))
print('harita metinleri:', [y[2] for t in HARITA if t['id'] in ('siyah', 'yan', 'alt') for y in t['yer']])
print('ses türü', len(sesler), 'kopyalanacak epidemic', len(kopyalanacak))
print('veri.json', os.path.getsize(os.path.join(K, '..', 'veri.json')), 'bayt')
