#!/usr/bin/env python3
"""Shorts bölümü verisi (23 Kas 2026, Marka Beyni 1.21): uzun videoların kesit adayları ve kesit seçimi için döküm ve 9:16 vekil.
- Kendini Eğit: `kesitOneri` (girdi/ke_kesit_oneri_v1.json; üreten videolar/kendini-egit/kurgu/kod/kesit_oneri.py),
  `dokum` ([[kelime, baş, son]], V2'nin dökümü girdi/v2_dokum_tam.json; kesme işaretiyle başlayan parça önceki kelimeye eklenir),
  `vekil916` (medya/ke916/ke916_00–09.mp4; pano/aktar/kesit/ke916.sh), `shBolum` (şeritteki bölüm başları).
- `dalga` (Kendini Eğit ve Ajan): şeridin arkasındaki ses dalgası, girdi/ke_dalga.json ve ajan_dalga.json (kod/dalga_cikar.py, vekilin sesinden).
- Ajan: dökümü ve vekili veri_kur.py'de; mevcut shortların kesitleri Shorts bölümünde onaylı olarak görünür (sayfa kurar).
veri_kur.py sonunda ekle(veri) çağrılır. Tek başına çalışınca ../veri.json'u yerinde günceller (veri_kur.py'nin iki girdisi,
muadil_index.html ve eski_veri.json, Mac yedeğinde yok; 23 Kas'tan beri taban veri.json)."""
import json, os

K = os.path.dirname(os.path.abspath(__file__))
G = os.path.join(K, 'girdi')


def dokum_duz(segler):
    o = []
    for s in segler:
        for w in s.get('kelimeler') or []:
            k = w['k'].strip()
            if o and k[:1] in "'’":
                o[-1][0] += k; o[-1][2] = round(w['s'], 2)
            else:
                o.append([k, round(w['b'], 2), round(w['s'], 2)])
    return o


def ekle(veri):
    vs = {v['id']: v for v in veri['videolar']}
    ke = vs['kendini-egit']
    d = json.load(open(os.path.join(G, 'v2_dokum_tam.json'), encoding='utf-8'))
    seg = d['segmentler']
    ke['dokum'] = dokum_duz(seg)
    ke['vekil916'] = {'parcalar': [f'medya/ke916/ke916_{i:02d}.mp4' for i in range(10)], 'uz': 180, 'sure': 1703.36}
    ke['kesitOneri'] = json.load(open(os.path.join(G, 'ke_kesit_oneri_v1.json'), encoding='utf-8'))
    bas = lambda i: round(seg[i]['kelimeler'][0]['b'], 2)
    ke['shBolum'] = [{'t': 0, 'ad': 'Giriş'}, {'t': bas(58), 'ad': '1 Seç'}, {'t': bas(197), 'ad': '2 Sindir'},
                     {'t': bas(327), 'ad': '3 Uygula'}, {'t': bas(465), 'ad': '4 Ustalaş'}, {'t': bas(516), 'ad': 'Kapanış'}]
    for o in ke['kesitOneri']:
        assert 30 <= o['son'] - o['bas'] <= 60 and o['tarz'] in ('t1', 't2', 't3'), o['id']
    # Shorts şeridinin arkasındaki ses dalgası (23 Kas): 9:16 vekilin sesinden, 0,5 sn'de bir 0–100 (kod/dalga_cikar.py)
    for vid, f in (('kendini-egit', 'ke_dalga.json'), ('ajan', 'ajan_dalga.json')):
        yol = os.path.join(G, f)
        if vid in vs and os.path.exists(yol):
            d = json.load(open(yol, encoding='utf-8')); vs[vid]['dalga'] = {'adim': d['adim'], 'v': d['v']}
    shortlar_long_gibi(veri)
    return veri


# ---------- Shortlar Long gibi (23 Kas, Marka Beyni 1.22): yol Kesit, Tarz, Kareler, Pilot, Short, Yayın ----------
SHORT_YAYIN = {'tip': 'yayin', 'surum': 'Yayından sonra', 'surumId': 'yayin', 'eksik': [{'id': 'tutma', 'ad': 'İzleyici tutma: Studio grafiği ya da dosyası'}]}
# Short 11 (Tarz 3): sahneler ve katmanlar tarzın planından (girdi/s11_plan_T3t.json = shorts /Tarz 3/kalip/kod/T3_11_kod.tar içindeki plan_T3t.json)
S11_SAHNE = [  # id, ad, satır, yazılar, duran karenin anı (sn), olaylar {ad: (plan anahtarı, etiket)}
    ('hook', "Hook: 4 şey, 4A", "Berk yakın kadrajda; «4 şey»de göğüs altında dört nokta, «4A»da büyük 4A (A Sedef); sonra kamera aşağı akar.", ['4A'], 4.6, {'dort': ('hook.dort', '«4 şey»'), 'dortA': ('hook.dortA', '«4A»')}),
    ('liste', "4A: dört durak", "Sedef hat boyunca dört durak kendi sözcüğünde belirir, kamera her durağa iner; sonda dördü ve döngü oku birlikte.", ['ANLAR', 'ADIMLARI PLANLAR', 'AKSİYONA GEÇER', 'ANALİZ EDİP DÜZELTİR'], 9.9, {'dongu': ('dongu', 'Döngü oku')}),
    ('a1', "1 · Anlar", "Kamera ANLAR halkasına girer: AJAN, SEN, HEDEF; mevcut durum taranır, sorun kırmızı halkayla işaretlenir; DANIŞMAN ≈ AJAN.", ['ANLAR', 'AJAN', 'SEN', 'HEDEF', 'DANIŞMAN'], 16.0, {'sorun': ('lens.sorun', 'Sorun kırmızı'), 'danisman': ('lens.danisman', '«danışman»')}),
    ('a2', "2 · Adımları planlar", "HEDEF ve AJAN; üç iş kartı sıraya girer, Sedef yol hedefe çizilir; ARAÇLAR, ajan ikisini seçer, yeni araç dişlisi yerine oturur.", ['ADIMLARI PLANLAR', 'HEDEF', 'AJAN', 'ARAÇLAR', 'YENİ ARAÇ'], 29.6, {'sira': ('L2.sira', '«hangi sırayla»'), 'araclar': ('L2.araclar', 'Araçlar')}),
    ('a3', "3 · Aksiyona geçer", "SEN ve AJAN; «ŞUNU YAP» kartı söner; YETKİLER içinde ajan araçları kullanır, ilerleme halkası dolar.", ['AKSİYONA GEÇER', 'SEN', 'AJAN', 'ŞUNU YAP', 'YETKİLER'], 40.6, {'kart': ('L3.kart', '«şunu yap»'), 'yetki': ('L3.yetki', 'Yetkiler')}),
    ('a4', "4 · Analiz edip düzeltir", "SONUÇ taranır; hedefe giden çizgi yarıda kalır; plan adımı 2 kırmızı olur, yenisiyle değişir; yeniden dener, hedef parlar.", ['ANALİZ EDİP DÜZELTİR', 'SONUÇ', 'HEDEF'], 52.75, {'hata': ('L4.hata', 'Hata'), 'dene': ('L4.dene', '«yeniden dener»')}),
    ('fin', "Kapanış: çalışma döngüsü", "Dört durağın tamamı; her durak kendi sözcüğünde nabız atar, aradaki hatta nabız akar; döngü oku parlar.", ['ANLAR', 'ADIMLARI PLANLAR', 'AKSİYONA GEÇER', 'ANALİZ EDİP DÜZELTİR'], 58.6, {'dongu': ('fin.dongu', 'Döngü oku'), 'budur': ('fin.budur', '«budur»')}),
]


def short11(veri, fps=25):
    v = next((x for x in veri['videolar'] if x['id'] == 'short-11'), None)
    if not v:
        return
    P = json.load(open(os.path.join(G, 's11_plan_T3t.json'), encoding='utf-8'))
    ip, sa, T = P['ipucu'], P['ipucu']['sahne'], P['sure']
    e0, e1 = sa['egim']
    ak = sa['aktif']
    sinir = {'hook': (0.0, e1), 'liste': (e0, ak[0][0]), 'a1': (ak[0][0], ak[1][0]), 'a2': (ak[1][0], ak[2][0]),
             'a3': (ak[2][0], ak[3][0]), 'a4': (ak[3][0], ak[3][1]), 'fin': (ak[3][1], T)}
    def anahtar(k):
        o = sa
        for p in k.split('.'):
            o = o[p]
        return o
    # altyazı öbeklerinden kelime zamanları (shortun kendi zamanı)
    W = []
    for c in ip['altyazi']:
        for i, (k, t, _) in enumerate(c['s']):
            s_ = c['s'][i + 1][1] if i + 1 < len(c['s']) else c['t1']
            W.append({'k': k, 'b': round(t, 2), 's': round(s_, 2)})
    kareler = []
    for sid, ad, satir, yazilar, ka, olay in S11_SAHNE:
        a, b = sinir[sid]
        f0, f1 = int(round(a * fps)), int(round(b * fps))
        t0 = f0 / fps
        o = {'id': sid, 'ad': ad, 'satir': satir, 'f0': f0, 'f1': f1, 'tur': 'animasyon', 'canli': False, 't0': round(t0, 2),
             'kelimeler': [{'k': w['k'], 'b': round(w['b'] - t0, 2), 's': round(w['s'] - t0, 2)} for w in W if t0 <= w['b'] < b],
             'olay': {k: round(anahtar(pk) - t0, 2) for k, (pk, _) in olay.items()},
             'olayAd': {k: et for k, (_, et) in olay.items()},
             'yazilar': yazilar, 'kare': f'medya/kare/s11/{sid}.jpg', 'kareT': round(ka - t0, 2)}
        kareler.append(o)
    v['kareler'] = kareler
    v['duraklar']['kareler'] = {'tip': 'kareler', 'src': 'medya/s11.mp4', 'ses': 'medya/s11.mp4', 'surum': '21 Kas', 'surumId': '21kas'}
    sh = v['duraklar'].setdefault('short', {})
    b = lambda sid: sinir[sid]
    sh['serit'] = {'sure': T, 'katmanlar': [
        {'id': 'hook', 'ad': 'Hook', 'ogeler': [{'a': 0.0, 'b': round(e1, 2), 'ad': 'Berk, «4 şey», 4A', 'tur': 'berk', 'kare': 'hook'}]},
        {'id': 'motion', 'ad': 'Motion', 'ogeler': [{'a': round(b(k['id'])[0], 2), 'b': round(b(k['id'])[1], 2), 'ad': k['ad'], 'tur': 'animasyon', 'kare': k['id']} for k in kareler if k['id'] != 'hook']},
        {'id': 'yazi', 'ad': 'Büyük yazı', 'ogeler': [{'a': round(sa['hook']['dortA'], 2), 'b': round(e1, 2), 'ad': '4A', 'tur': 'yan', 'kare': 'hook'}] +
            [{'a': round(x0, 2), 'b': round(x1, 2), 'ad': ad, 'tur': 'yan', 'kare': f'a{i + 1}'} for i, ((x0, x1), ad) in enumerate(zip(ak, ['ANLAR', 'ADIMLARI PLANLAR', 'AKSİYONA GEÇER', 'ANALİZ EDİP DÜZELTİR']))]},
        {'id': 'alt', 'ad': 'Altyazı', 'ogeler': [{'a': round(c['t0'], 2), 'b': round(c['t1'], 2), 'ad': ' '.join(x[0] for x in c['s']), 'tur': 'alt'} for c in ip['altyazi']]},
        {'id': 'ses', 'ad': 'Ses (Tarz 3: yalnız konuşma)', 'ogeler': [], 'isaretler': []},
    ]}
    return kareler


def shortlar_long_gibi(veri):
    for v in veri['videolar']:
        if v.get('ana'):
            v.setdefault('duraklar', {}).setdefault('yayin', dict(SHORT_YAYIN))
    return short11(veri)


if __name__ == '__main__':
    p = os.path.join(K, '..', 'veri.json')
    v = ekle(json.load(open(p, encoding='utf-8')))
    json.dump(v, open(p, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
    ke = next(x for x in v['videolar'] if x['id'] == 'kendini-egit')
    print('veri.json:', os.path.getsize(p), 'bayt; KE döküm', len(ke['dokum']), 'kelime, aday', len(ke['kesitOneri']), ', bölüm', len(ke['shBolum']))
