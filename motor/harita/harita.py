#!/usr/bin/env python3
# harita.py: ContentOS harita motoru. Haritanın yaratıcı kısmı Claude'da (hangi cümlede ne olacağı); motor zamanları, kareleri, sayımı,
# denetimi ve sonraki motorların okuyacağı planı çıkarır.
#   kelimeler VIDEO   kesilmiş sesin dökümünden ses enerjisine oturan kelime listesi (harita_kelimeler.json) ve Claude'un okuyacağı
#                     cümle listesi (harita_girdi.txt: her cümle kelime sırası ve zamanıyla)
#   kur VIDEO         Claude'un taslağından (harita_taslak.json) panonun haritasını kurar (harita.json) ve özetini yazar (harita_ozet.txt)
#   plan VIDEO        onaylı haritadan birleştirme planı (plan.json: sıra, anlık zoom, alt metin katmanları, açılar, slaytlar) ve sahne
#                     işleri (is_siyah, is_alt, is_yan, is_haber, is_sahne)
# Sahne (sunum) videolarında taslağa üç anahtar daha girer:
#   "kamera": "on"                          Berk şeridinin varsayılan kamerası
#   "acilar": [{"k": 0, "aci": "on"}, {"k": 14, "aci": "split", "kam": "yan", "z": 1.15}, {"k": 50, "aci": "slayt"}, ...]
#                                           k. kelimenin başında açı değişir: kamera adı (Berk tam ekran), split (Berk solda sütunda,
#                                           slayt sağda), slayt (slayt tam ekran). Bir sonraki girişe kadar sürer.
#   "slaytlar": [{"k": 0, "no": 1, "dosya": "s001.jpg"}, {"k": 22, "no": 4, "dosya": "s004.jpg", "tur": "B2"}, ...]
#                                           slayt izi: k. kelimede o slayt girer (görünsün görünmesin sürer). tur: A2 yeni slayt,
#                                           B2 aynı slaydın sonraki adımı, B3 ekleme, A3 çapraz geçiş; boşsa kesme. Dosyalar kurgu/slaytlar.
#   "k" yerine "t" (saniye) ya da "f" (kare) verilebilir.
# Taslak: {"tasarim_yonu": "...", "bolumler": [{"ad", "k0"}], "ogeler": [{"tip", "k0", "k1", "ekran": [...], "ne", "kosul", "kaynak",
#          "capa": [k, ...], "t0"?, "t1"?, "id"?}]}. tip: animasyon, siyah, alinti, haber, harita, bolum, alt, yan, zoom, broll, arsiv, ekran.
# Kurallar Kendini Eğit haritasından (harita_ilk5_v3): t0 ilk kelimenin oturmuş başı, t1 son kelimenin oturmuş sonu (siyah ve alt 0,5 sn,
# haber 0,4 sn okuma payı); ardından gelen tam ekran öğeye 1 sn'den yakınsa ona bitişir; kare = round(t * kare hızı).
import os, sys, json, re, argparse
import numpy as np
KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))           # .../ContentOS/motor
sys.path.insert(0, KOK)
from ortak.ortak import Video, joku, jyaz, bugun, fmt, parmak
from ortak.wavio import Wav

TAM = {'animasyon', 'haber', 'siyah', 'alinti', 'harita', 'bolum', 'ekran'}      # tam ekran
KOSULLU = {'broll', 'arsiv'}                                                     # malzeme gelirse tam ekran
USTTE = {'alt', 'zoom'}                                                          # Berk'in üstünde
KATMAN = {'yan'}                                                                 # kendi parçası: Berk yanda, metin öbür yanda (yan metin kiti)
YANK = {'yank'}                                                                  # yan kadraj: motor Berk'i sağa alır (yüz izlenir), metin katmanı üstüne biner
METINLI = {'siyah', 'alinti', 'alt', 'yan', 'bolum', 'harita', 'haber'}
OKUMA = {'siyah': 0.5, 'alinti': 0.5, 'alt': 0.5, 'haber': 0.4}
TUR = {'animasyon': 'animasyon', 'haber': 'haber', 'siyah': 'siyah', 'alinti': 'siyah', 'alt': 'alt', 'yan': 'yan', 'yank': 'yan', 'zoom': 'zoom',
       'broll': 'kayit', 'arsiv': 'kayit', 'ekran': 'kayit', 'harita': 'yapi', 'bolum': 'yapi'}   # panonun tür adları (veri_kur.py)
ON_EK = {'animasyon': 'sahne', 'siyah': 'siyah', 'alinti': 'alinti', 'haber': 'haber', 'harita': 'harita', 'bolum': 'bolum', 'alt': 'alt',
         'yan': 'yan', 'yank': 'yank', 'zoom': 'zoom', 'broll': 'stok', 'arsiv': 'arsiv', 'ekran': 'ekran'}


def _ar(v):
    a = joku(v.k('kesim_aralik.json')); fn, fd = (int(x) for x in a['fps'].split('/'))
    return a, fn / fd


# ---------- kelimeler ----------
def otur(W, x, SR=16000):
    """kelime başı ve sonunu ses enerjisine oturtur (Kendini Eğit hattının ses_otur.py'si). W: [{k, b, s, p}] → bs, ss eklenir."""
    HOP, WIN = 80, 320; n = (len(x) - WIN) // HOP
    db = np.empty(n, dtype=np.float32)
    for i0 in range(0, n, 20000):   # bellek için parça parça
        i1 = min(n, i0 + 20000); idx = np.arange(i0, i1)[:, None] * HOP + np.arange(WIN)[None, :]
        db[i0:i1] = 20 * np.log10(np.sqrt((x[idx] ** 2).mean(axis=1) + 1e-12))
    taban = float(np.percentile(db, 8)); tepe = float(np.percentile(db, 95)); esik = max(taban + 12, tepe - 32); var = db > esik
    def t2i(t): return int(max(0, min(n - 1, round(t * SR / HOP))))
    def i2t(i): return i * HOP / SR
    def surekli(i, yon, uzun, deger):
        a, b = (i, i + uzun) if yon > 0 else (i - uzun + 1, i + 1)
        a = max(0, a); b = min(n, b)
        return b > a and bool((var[a:b] == deger).all())
    for k, w in enumerate(W):
        b, s = w['b'], w['s']; i = t2i(b); yeni = b
        if not var[i]:
            j = i; son = t2i(min(s, b + 1.6))
            while j < son and not surekli(j, +1, 6, True): j += 1
            if j < son: yeni = i2t(j)
        else:
            j = i; ilk = t2i(max(b - 0.25, W[k - 1]['s'] - 0.05 if k else 0))
            while j > ilk and var[j - 1]: j -= 1
            if j > ilk and surekli(j - 1, -1, 10, False): yeni = i2t(j)
        # kuyruk kuralı (27 Kas, 7 beceri): duraksamadan sonraki kelimeyi döküm, önceki kelimenin sönen kuyruğunda başlatabiliyor (0,3-0,5 sn
        # erken). Başın 0,30 sn içinde en az 0,15 sn'lik sessizlik başlıyorsa kelime o sessizlikten sonraki ilk sesle başlar (kendi sonundan önceyse).
        i = t2i(yeni); j = i; son_ = min(n - 31, i + 60)
        while j <= son_ and not surekli(j, +1, 30, False): j += 1
        if j <= son_:
            j2 = j + 30; bit = t2i(min(s - 0.03, yeni + 1.0))
            while j2 < bit and not surekli(j2, +1, 6, True): j2 += 1
            if j2 < bit: yeni = i2t(j2)
        w['bs'] = round(float(yeni), 3)
        i = t2i(s); yeni = s
        if not var[i]:
            j = i; ilk = t2i(max(w['bs'], s - 1.6))
            while j > ilk and not surekli(j, -1, 6, True): j -= 1
            if j > ilk: yeni = i2t(j + 1)
        else:
            j = i; son = t2i(min(s + 0.25, W[k + 1]['b'] + 0.05 if k + 1 < len(W) else s + 0.25))
            while j < son and var[j]: j += 1
            if j < son and surekli(j, +1, 10, False): yeni = i2t(j)
        w['ss'] = round(float(yeni), 3)
    return dict(esik_db=round(esik, 1), taban_db=round(taban, 1), tepe_db=round(tepe, 1))


def kelimeler(v):
    W = []
    for l in open(v.k('dokum_kesilmis.jsonl')):
        for t, s, e, p in json.loads(l)['w']:
            if t.strip(): W.append(dict(k=t.strip(), b=float(s), s=float(e), p=p))
    W.sort(key=lambda w: (w['b'], w['s']))
    x = Wav(v.i('kesilmis_16k.wav')).oku()[:, 0].astype(np.float32) / 32768
    bilgi = otur(W, x)
    jyaz(v.k('harita_kelimeler.json'), W, girinti=None)
    # cümle listesi
    satir = [f"# {v.id} · harita girdisi ({bugun()}): kesilmiş videonun cümleleri. [k0–k1] kelime sırası, zaman kesilmiş videoda.", '']
    i = 0
    while i < len(W):
        j = i
        while j + 1 < len(W) and not (W[j]['k'][-1:] in '.?!…' or W[j + 1]['bs'] - W[j]['ss'] > 0.9): j += 1
        metin = ' '.join(w['k'] for w in W[i:j + 1])
        ara = (W[j + 1]['bs'] - W[j]['ss']) if j + 1 < len(W) else 0
        satir.append(f"[{i}–{j}] {fmt(W[i]['bs'])}  {metin}" + (f"   ‖ {ara:.1f} sn" if ara >= 1.2 else ''))
        i = j + 1
    open(v.k('harita_girdi.txt'), 'w').write('\n'.join(satir) + '\n')
    open(v.i('harita_girdi_parmak.txt'), 'w').write(parmak(v.k('dokum_kesilmis.jsonl')))
    return f"{len(W)} kelime, {len(satir) - 2} cümle; enerji eşiği {bilgi['esik_db']} dB"


# ---------- kur ----------
def kur(v):
    W = joku(v.k('harita_kelimeler.json')); tas = joku(v.k('harita_taslak.json'))
    if not W or not tas: raise RuntimeError('harita_kelimeler.json ya da harita_taslak.json yok')
    ar, FPS = _ar(v); T = ar['kesilmis_sure']; uyari = []
    og = sorted(tas['ogeler'], key=lambda o: (o.get('t0') if o.get('t0') is not None else W[o['k0']]['bs']))
    sayac = {}
    for o in og:
        tip = o['tip']
        if tip not in TUR: uyari.append(f"bilinmeyen tip: {tip}")
        if not (0 <= o['k0'] <= o['k1'] < len(W)): raise RuntimeError(f"kelime sırası geçersiz: {o}")
        sayac[tip] = sayac.get(tip, 0) + 1
        o.setdefault('id', f"{ON_EK.get(tip, tip)}{sayac[tip]}")
        if o.get('f0') is not None: o['t0'] = o['f0'] / FPS                # kare verildiyse zaman ondan (açı izine ve kesime tam oturtmak için)
        if o.get('f1') is not None: o['t1'] = o['f1'] / FPS
        if o.get('t0') is None: o['t0'] = W[o['k0']]['bs']
        if o.get('t1') is None: o['t1'] = round(W[o['k1']]['ss'] + OKUMA.get(tip, 0.0), 3)
        if tip in METINLI and not o.get('ekran'): uyari.append(f"{o['id']}: ekrandaki metin boş")
    for a, b in zip(og[:-1], og[1:]):   # ardındaki tam ekran öğeye bitişme
        if a['tip'] in TAM | KOSULLU | KATMAN and b['tip'] in TAM | KOSULLU | KATMAN and 0 <= b['t0'] - a['t1'] < 1.0: a['t1'] = b['t0']
    tam = [o for o in og if o['tip'] in TAM | KATMAN]; kos = [o for o in og if o['tip'] in KOSULLU]
    for a, b in zip(sorted(tam + kos, key=lambda o: o['t0'])[:-1], sorted(tam + kos, key=lambda o: o['t0'])[1:]):
        if b['t0'] < a['t1'] - 0.02: uyari.append(f"çakışma: {a['id']} ({fmt(a['t0'])}–{fmt(a['t1'])}) ile {b['id']} ({fmt(b['t0'])})")
    for u in [o for o in og if o['tip'] in USTTE]:   # Berk'in üstündeki öğe tam ekranın altında kalmasın
        for t in tam:
            if u['t0'] < t['t1'] - 0.05 and t['t0'] < u['t1'] - 0.05: uyari.append(f"{u['id']} ({fmt(u['t0'])}) tam ekran {t['id']} ile üst üste")
    ogeler = []
    for no, o in enumerate(og, 1):
        t0, t1 = round(float(o['t0']), 2), round(float(o['t1']), 2)
        capa = []
        for c in o.get('capa') or []:
            k, ne = (c, None) if isinstance(c, int) else (c['k'], c.get('ne'))
            capa.append(dict(k=k, kelime=W[k]['k'], t=round(W[k]['bs'], 3), ne=ne))
        d = dict(no=no, id=o['id'], tip=o['tip'], k0=o['k0'], k1=o['k1'], ilk_kelime=W[o['k0']]['k'], son_kelime=W[o['k1']]['k'],
                 t0=t0, t1=t1, f0=int(o['f0']) if o.get('f0') is not None else int(round(t0 * FPS)),
                 f1=int(o['f1']) if o.get('f1') is not None else int(round(t1 * FPS)), sure=round(t1 - t0, 2), ekran=o.get('ekran') or [],
                 ne=o.get('ne', ''), kosul=o.get('kosul'), sahne=o.get('sahne'), parca=o.get('parca'), kaynak=o.get('kaynak'),
                 taslak_kare=o.get('taslak_kare'), malzeme=o.get('malzeme'), capa=capa)
        for a in ('kam', 'ayar', 'bicim'):                                # yan kadraj: kamera, kadraj ayarı, metnin biçimi (liste | cumle)
            if o.get(a) is not None: d[a] = o[a]
        ogeler.append(d)
    tsn = sum(o['sure'] for o in ogeler if o['tip'] in TAM); ksn = tsn + sum(o['sure'] for o in ogeler if o['tip'] in KOSULLU)
    kes = []; F = 0
    for f0, n in ar['aralik'][:-1]: F += n; kes.append(F)
    F1 = int(round(T * FPS))

    # açı izi ve slayt izi (sahne videoları): değişim k. kelimenin başında, kelimeden önceki boşluğun içinde; yakında kesim birleşimi
    # varsa (14 kare öncesine, 8 kare sonrasına kadar) değişim o kesimin karesine oturur (masterclass: «slayt kesimle girer»).
    def degisim_karesi(x):
        if x.get('f') is not None: return int(x['f'])
        if x.get('t') is not None: f = int(round(float(x['t']) * FPS))
        else:
            k = x['k']
            if not (0 <= k < len(W)): raise RuntimeError(f"kelime sırası geçersiz: {x}")
            if k == 0: return 0
            bos = max(0.0, W[k]['bs'] - W[k - 1]['ss']); f = int(round((W[k]['bs'] - min(0.10, bos / 2)) * FPS))
        yakin = [c for c in kes if -14 <= c - f <= 8]
        return min(yakin, key=lambda c: abs(c - f)) if yakin else f
    kam_adlari = [k['ad'] for k in v.kameralar]
    acilar = []
    for x in tas.get('acilar') or []:
        a = dict(x, f=degisim_karesi(x)); a['t'] = round(a['f'] / FPS, 2)
        if a['aci'] not in kam_adlari + ['split', 'slayt']: raise RuntimeError(f"bilinmeyen açı: {x} (kameralar: {kam_adlari}; split; slayt)")
        if x.get('k') is not None: a['kelime'] = W[x['k']]['k']
        acilar.append(a)
    acilar.sort(key=lambda a: a['f'])
    for a, b in zip(acilar[:-1], acilar[1:]):
        if b['f'] - a['f'] < int(round(FPS)): uyari.append(f"açı {a['aci']} ({fmt(a['t'])}) 1 saniyeden kısa")
        if a['aci'] == b['aci'] and a.get('kam') == b.get('kam'): uyari.append(f"açı {fmt(b['t'])}: öncekiyle aynı ({b['aci']})")
    if acilar and acilar[0]['f'] != 0: uyari.append('açı izi videonun başından başlamıyor; baştaki boşlukta varsayılan kamera')
    slaytlar = []
    for x in tas.get('slaytlar') or []:
        a = dict(x, f=degisim_karesi(x)); a['t'] = round(a['f'] / FPS, 2)
        if x.get('k') is not None: a['kelime'] = W[x['k']]['k']
        slaytlar.append(a)
    slaytlar.sort(key=lambda a: a['f'])
    if any(a['aci'] in ('split', 'slayt') for a in acilar) and not slaytlar: uyari.append('açı izinde split ya da slayt var ama slayt izi boş')
    # slaytın göründüğü açıya (split, slayt) girilirken giren slayt kesmeyle girer: az önce görünmeyen slayttan yumuşak geçiş çizilmez.
    # Split içinde yalnız sütunun kamerası değişiyorsa (split → split) slayt yerinde durur: geçiş türü taslaktaki gibi kalır.
    giris = [a['f'] for i, a in enumerate(acilar) if a['aci'] in ('split', 'slayt') and not (i and a['aci'] == 'split' and acilar[i - 1]['aci'] == 'split')]
    for x in slaytlar:
        yakin = [g for g in giris if abs(g - x['f']) <= int(round(0.5 * FPS))]
        if not yakin: continue
        g = min(yakin, key=lambda g: abs(g - x['f']))
        if x.get('tur') in ('B2', 'B3', 'A3'): x['tur_taslak'] = x['tur']; x['tur'] = 'A2'
        if x['f'] != g: x['f'] = g; x['t'] = round(g / FPS, 2)
    slaytlar.sort(key=lambda a: a['f'])
    for a, b in zip(slaytlar[:-1], slaytlar[1:]):
        if b['f'] <= a['f']: uyari.append(f"slayt {b.get('no') or b['dosya']} öncekiyle aynı karede ({fmt(b['t'])})")
    eski = joku(v.k('harita.json')) or {}
    surum = eski.get('surum', 'v0')
    if eski and (eski.get('ogeler') != ogeler or eski.get('acilar', []) != acilar or eski.get('slaytlar', []) != slaytlar):
        n = int(re.sub(r'\D', '', surum) or 0) + 1; surum = f'v{n}'
        jyaz(v.k(f"harita_{eski.get('surum', 'v0')}.json"), eski)
    elif not eski: surum = 'v1'
    h = dict(video=v.id, kaynak='kesilmiş video (ham kesim motoru)', fps=round(FPS, 3), kapsam=dict(t0=0.0, t1=T, f1=int(round(T * FPS))), durum='taslak',
             surum=surum, tasarim_yonu=tas.get('tasarim_yonu'), tarih=bugun(), kelime_dosyasi='harita_kelimeler.json', kesimler=kes,
             bolumler=tas.get('bolumler', []), ogeler=ogeler,
             sayim=dict(tam_ekran_giris=len([o for o in ogeler if o['tip'] in TAM]), tam_ekran_sn=round(tsn, 1), tam_ekran_oran=round(100 * tsn / max(1, T), 1),
                        kosullu_dahil_sn=round(ksn, 1), kosullu_dahil_oran=round(100 * ksn / max(1, T), 1)),
             pano=dict(kelimeler=[{'k': w['k'], 'b': round(w['bs'], 2)} for w in W],
                       tur={k: x for k, x in TUR.items() if k not in YANK or any(o['tip'] in YANK for o in ogeler)}), uyari=uyari)
    if tas.get('kamera') or acilar or slaytlar: h.update(kamera=tas.get('kamera'), acilar=acilar, slaytlar=slaytlar)   # sahne videosu
    jyaz(v.k('harita.json'), h)
    s = [f"# {v.id} · harita {surum} ({bugun()})", '',
         f"{len(ogeler)} öğe; tam ekran {h['sayim']['tam_ekran_giris']} giriş, {tsn:.0f} sn (%{h['sayim']['tam_ekran_oran']}), malzeme gelirse %{h['sayim']['kosullu_dahil_oran']}.", '']
    s += [f"{o['no']:>2}. {fmt(o['t0'])}–{fmt(o['t1'])} ({o['sure']:.1f} sn) {o['tip']:<9} {o['id']:<16} «{' / '.join(o['ekran'])[:70]}» {('· ' + o['kosul']) if o['kosul'] else ''}" for o in ogeler]
    if acilar:
        sn = {}
        for a, b in zip(acilar, acilar[1:] + [dict(f=F1)]):
            ad = a['aci'] if a['aci'] not in ('split',) else f"split ({a.get('kam') or 'varsayılan'})"; sn[ad] = sn.get(ad, 0) + (b['f'] - a['f']) / FPS
        s += ['', f"## Açılar ({len(acilar)} değişim; " + ', '.join(f'{k} {x:.0f} sn' for k, x in sn.items()) + ')']
        s += [f"{fmt(a['t'])} (kare {a['f']}) {a['aci']:<6} {a.get('kam') or '':<4} «{a.get('kelime', '')}»" for a in acilar]
    if slaytlar: s += ['', f'## Slaytlar ({len(slaytlar)} giriş)'] + [f"{fmt(a['t'])} (kare {a['f']}) {a.get('no') or a['dosya']} {a.get('tur') or 'kesme':<5} «{a.get('kelime', '')}»" for a in slaytlar]
    if uyari: s += ['', '## Uyarılar'] + [f'- {u}' for u in uyari]
    open(v.k('harita_ozet.txt'), 'w').write('\n'.join(s) + '\n')
    return (f"harita {surum}: {len(ogeler)} öğe, tam ekran %{h['sayim']['tam_ekran_oran']}" + (f", {len(acilar)} açı değişimi, {len(slaytlar)} slayt girişi" if acilar or slaytlar else '')
            + (f", {len(uyari)} uyarı" if uyari else ''))


# ---------- plan ----------
def satirla(metin, en=22):
    """büyük harf, en çok ~22 karakterlik satırlar (siyah ekran ve alt metin kartları için ilk öneri)."""
    out, cur = [], ''
    for kel in metin.split():
        if cur and len(cur) + 1 + len(kel) > en: out.append(cur); cur = kel
        else: cur = (cur + ' ' + kel).strip()
    if cur: out.append(cur)
    return out


def buyuk(s): return s.replace('i', 'İ').replace('ı', 'I').upper()


def plan(v):
    h = joku(v.k('harita.json')); W = joku(v.k('harita_kelimeler.json'))
    if not h: raise RuntimeError('harita.json yok')
    ar, FPS = _ar(v); F1 = h['kapsam']['f1']; og = h['ogeler']
    def kesin(o): return not o.get('kosul') or bool(o.get('malzeme'))   # koşullu öğe malzemesi gelince plana girer
    tam = sorted([o for o in og if o['tip'] in TAM | KOSULLU | KATMAN | YANK and kesin(o)], key=lambda o: o['f0'])
    kosullu = [dict(id=o['id'], tip=o['tip'], f0=o['f0'], f1=o['f1'], kosul=o['kosul']) for o in og if o['tip'] in TAM | KOSULLU | KATMAN and not kesin(o)]
    sira = []; cur = 0; nb = 0
    AC = h.get('acilar') or []; vk = h.get('kamera'); say = {'split': 0, 'slayt': 0}
    def berk(a, b):
        """Berk'in göründüğü aralık. Açı izi varsa ona göre bölünür: kamera (Berk şeridi), split (Berk solda, slayt sağda), slayt (tam ekran)."""
        nonlocal nb
        if b - a <= 0: return
        if not AC:
            nb += 1; sira.append(dict(id=f'b{nb:02d}', tip='berk', f0=a, f1=b, dosya=f'b{nb:02d}.mp4')); return
        sinir = ([dict(f=0, aci=vk or v.ana['ad'])] if AC[0]['f'] > 0 else []) + AC
        for x, y in zip(sinir, sinir[1:] + [dict(f=F1)]):
            p, q = max(a, x['f']), min(b, y['f'])
            if q <= p: continue
            if x['aci'] in ('split', 'slayt'):
                say[x['aci']] += 1; d = dict(id=f"{'sp' if x['aci'] == 'split' else 'sl'}{say[x['aci']]:02d}", tip=x['aci'], f0=p, f1=q)
                if x['aci'] == 'split':
                    d['kam'] = x.get('kam') or vk or v.ana['ad']
                    if x.get('z'): d['z'] = float(x['z'])
            else:
                nb += 1; d = dict(id=f'b{nb:02d}', tip='berk', f0=p, f1=q, kam=x['aci'])
            sira.append(d)
    for o in tam:
        berk(cur, o['f0'])
        if o['tip'] in YANK:
            sira.append(dict(id=o['id'], tip='yank', f0=o['f0'], f1=o['f1'], kam=o.get('kam') or vk or v.ana['ad'], **(o.get('ayar') or {})))
        elif o['tip'] == 'siyah' or o['tip'] == 'alinti':
            caps = [c['k'] for c in o['capa']] or [o['k0']]
            sinir = [o['f0']] + [int(round(W[k]['bs'] * FPS)) for k in caps if k != o['k0']] + [o['f1']]
            for i, (a, b) in enumerate(zip(sinir[:-1], sinir[1:])):
                ad = o['id'] + (chr(ord('a') + i) if len(sinir) > 2 else '')
                sira.append(dict(id=ad, tip=o['tip'], f0=a, f1=b, dosya=f'{ad}.mp4'))
        else:
            sira.append(dict(id=o['id'], tip={'animasyon': 'sahne'}.get(o['tip'], o['tip']), f0=o['f0'], f1=o['f1'], dosya=f"{o['id']}.mp4", kosul=o.get('kosul')))
        cur = o['f1']
    berk(cur, F1)
    # alt metin katmanı («Alt Metin Tarifi» v3, Kendini Eğit alt_hazirla.py): cümleden 0,07 sn önce başlar, cümle bitince 0,7 sn sonra biter
    def alt_kare(o): return int(round(((o['t0'] - 0.05) - 0.02) * FPS)), int(round((W[o['k1']]['ss'] + 0.7) * FPS))
    ust = [dict(id=o['id'], tip='alt', f0=alt_kare(o)[0], f1=alt_kare(o)[1], x=0, y=700) for o in og if o['tip'] == 'alt']
    ust += [dict(id=o['id'], tip='yank', f0=o['f0'], f1=o['f1'], x=0, y=0) for o in og if o['tip'] in YANK]     # yan kadrajın metin katmanı (liste, panel)
    p = dict(video=v.id, harita_surum=h['surum'], harita_parmak=parmak(v.k('harita.json')), fps=h['fps'], kare=F1, ses='kesilmiş ses (ham kesim motoru)', ses_kazanc_db=0.0,
             zoom=[[o['f0'], o['f1']] for o in og if o['tip'] == 'zoom'], kaynak_kesimleri=h['kesimler'], sira=sira, ust=ust, kosullu=kosullu)
    if AC or h.get('slaytlar'):
        p.update(kamera=vk, izle=True, slaytlar=[{a: x[a] for a in ('f', 'dosya', 'tur', 'no', 'bant', 'zoom', 'cx') if x.get(a) is not None} for x in h.get('slaytlar') or []])
    jyaz(v.k('plan.json'), p)
    def kel(o): return [dict(k=k, kelime=W[k]['k'], t0=W[k]['bs'], t1=W[k]['ss']) for k in range(o['k0'], o['k1'] + 1)]
    siyah = []
    for s in [x for x in sira if x['tip'] in ('siyah', 'alinti')]:
        o = next(o for o in og if s['id'].startswith(o['id']))
        i = ord(s['id'][-1]) - ord('a') if s['id'] != o['id'] else 0
        metin = o['ekran'][min(i, len(o['ekran']) - 1)] if o['ekran'] else ''
        son = max((W[k]['ss'] for k in range(o['k0'], o['k1'] + 1) if s['f0'] <= W[k]['bs'] * FPS < s['f1']), default=s['f1'] / FPS)
        siyah.append(dict(ad=s['id'], tip=o['tip'], satirlar=satirla(buyuk(metin)), f0=s['f0'], f1=s['f1'], son=round(son, 2)))
    jyaz(v.k('is_siyah.json'), siyah)
    jyaz(v.k('is_alt.json'), [dict(id=o['id'], satirlar=o['ekran'] if len(o['ekran']) > 1 else satirla(buyuk(' '.join(o['ekran'])), 26), bas=o['t0'],
                                    son=round(W[o['k1']]['ss'], 2), f0=alt_kare(o)[0], f1=alt_kare(o)[1]) for o in og if o['tip'] == 'alt'])
    jyaz(v.k('is_yan.json'), [dict(id=o['id'], ekran=o['ekran'], t0=o['t0'], t1=o['t1'], kelimeler=kel(o), **({'bicim': o.get('bicim'), 'f0': o['f0'], 'f1': o['f1'],
                                   'kam': o.get('kam')} if o['tip'] in YANK else {})) for o in og if o['tip'] in KATMAN | YANK])
    jyaz(v.k('is_haber.json'), [dict(id=o['id'], kaynak=o.get('kaynak'), ekran=o['ekran'], t0=o['t0'], t1=o['t1'], capa=o['capa'], kelimeler=kel(o)) for o in og if o['tip'] == 'haber'])
    jyaz(v.k('is_sahne.json'), [dict(id=o['id'], tip=o['tip'], ne=o.get('ne'), ekran=o['ekran'], t0=o['t0'], t1=o['t1'], f0=o['f0'], f1=o['f1'], capa=o['capa'],
                                      kosul=o.get('kosul')) for o in og if o['tip'] in ('animasyon', 'harita', 'bolum', 'broll', 'arsiv', 'ekran')])
    ns = {t: sum(1 for x in sira if x['tip'] == t) for t in sorted({x['tip'] for x in sira})}
    return (f"plan: {len(sira)} parça ({', '.join(f'{k} {n}' for k, n in ns.items())}), {len(p['zoom'])} zoom, malzeme bekleyen {len(kosullu)} öğe; "
            f"sahne işleri: siyah {len(siyah)}, alt {sum(1 for o in og if o['tip'] == 'alt')}, yan {sum(1 for o in og if o['tip'] == 'yan')}, haber {sum(1 for o in og if o['tip'] == 'haber')}")


def main():
    ap = argparse.ArgumentParser(prog='harita.py'); sp = ap.add_subparsers(dest='komut')
    for k in ('kelimeler', 'kur', 'plan'): a = sp.add_parser(k); a.add_argument('video')
    o = ap.parse_args()
    if not o.komut: ap.print_help(); return
    v = Video(o.video)
    print(v.id + ':', {'kelimeler': kelimeler, 'kur': kur, 'plan': plan}[o.komut](v))


if __name__ == '__main__':
    main()
