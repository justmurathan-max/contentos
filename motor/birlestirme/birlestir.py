#!/usr/bin/env python3
# birlestir.py: ContentOS birleştirme motoru. Harita motorunun planını (kurgu/plan.json) ve Claude'un ayarını (kurgu/birlestir_ayar.json)
# videoya çizer: Berk şeritleri (kamera eğrisi, anlık zoom), sahne klipleri, eksik sahne yerine yer tutucu, alt metin katmanları, ses.
# Sahne (sunum) videolarında planın açı izi de çizilir: kameralar arası geçiş (her kameranın kendi kaynağı), split (Berk solda sütunda
# yüzü izleyen kadrajla, slayt sağda) ve tam ekran slayt (slaytlar kurgu/slaytlar klasöründe; yerleşim ve geçişler duzen.py, yüz izi iz.py).
# İş parça parça yürür ve kaldığı yerden sürer: çizilen parçalar (Berk, split, slayt; ≤10 sn) → bölümler (60 sn, son kalite) → sürüm
# (bölümler art arda + ses). Değişmeyen parça ve bölüm önceki çizimden alınır.
#   durum VIDEO [--4k]                                  çizim tarifi: eksik sahneler, uyarılar, hazır parçalar
#   onizleme VIDEO [--kesit A,B] [--yer-tutucu] [--sure SN]   kısa önizleme (varsayılan ilk 2 dk; A, B saniye), 1080p
#                                                     --hizli (onizleme, dortk --kesit): bölümler yeniden kodlanmaz, parçalar akış kopyasıyla
#                                                     art arda konur (klipsiz ve katmansız aralıkta)
#   video VIDEO [--yer-tutucu] [--sure SN]            bütün video, 1080p
#   dortk VIDEO [--kesit A,B] [--sure SN]             son sürüm 4K (1080p onaylandıktan sonra; sahnelerin 4K kopyası gerekir);
#                                                     --kesit ile önce kısa 4K deneme (surumler/onizleme_4K_<konu>_<tarih>.mp4)
# Çıktı: videonun surumler/ klasörü (onizleme_<konu>_<tarih>.mp4, <Ad>_<tarih>_v<no>_<1080p|4K>.mp4); kayıt kurgu/birlestir_is/kayit.json,
# uyarılar kurgu/birlestir_denetim.txt. Ayar dosyası (hepsi isteğe bağlı): kaynak, ses, ses_kazanc_db, ses_sinir, ses_hedef_lufs,
# kamera {px, py, z0, zoom}, dosyalar {id: yol}, suzgec {id: ffmpeg süzgeci}, onizleme [a, b] sn, bolum_sn, parca_sn;
# çok kameralı videoda: kaynaklar {kamera: yol}, kameralar {kamera: {z0, ...}}, split {oran, kamera: {z, yuz_y}};
# kaynak_kaydirma {kamera: {kare, dosya_kare}}: kaynağın ilk `kare` karesi atlanır (dosya_kare tutmazsa hata; 30 Kas 2026).
# Zaman çizgisi (5 Ara 2026): kapsam [a, b] (planın kareleri: video a'da başlar, b'de biter), eklemeler [{id, kare, sure, slayt, gecis}]
# (planın `kare`sinde `sure` karelik görüntü araya girer: tam ekran slayt, kurgu/slaytlar'da; slayt yoksa klip kurgu/sahneler/<id>.mp4;
# gecis: slaydın girişi, duzen.TUR). Böyle videoda sürümün kareleri, kesit saniyeleri ve ses (ayardaki karışım) çıkışın zamanındadır.
import os, sys, re, json, math, time, shutil, argparse, datetime, subprocess
KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))          # .../ContentOS/motor
if KOK not in sys.path: sys.path.insert(0, KOK)
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ortak.ortak import Video, Butce, joku, jyaz, parmak, bugun, simdi, nfc, yol_coz, MAC, tmp_klasoru   # noqa: E402
from ortak import kamera as K                                                                            # noqa: E402
import berk                                                                                             # noqa: E402

SURUM = 'birlestirme-1'
TAM_TIP = {'sahne', 'siyah', 'alinti', 'haber', 'harita', 'bolum', 'ekran', 'yan', 'broll', 'arsiv'}
CIZILEN = ('berk', 'split', 'slayt', 'yank')                  # motorun kendi çizdiği parçalar; gerisi sahne klibi
YANK = dict(z=1.8, fx=0.69, fy=0.35, sol=0.62, sol_duz=None, giris=1.8, giris_egri=[0.19, 0.07], cikis=2.0, cikis_egri=[0.31, 0.13])
# yan kadraj varsayılanları: yakınlık, yüzün karedeki yeri, sol kararma (Ajan: 0,62; sol_duz [a, b] verilirse a'ya kadar düz, b'de biter),
# giriş ve çıkış rampaları (sn; eğri cubic-bezier(x1, 0, x2, 1))
OKUYUCU = 2                                                   # kare okuyucunun sürümü (2: ilk kareyi karenin zamanı seçer; berk.ilk_kare)
HIZLAR = [(23.976, (24000, 1001)), (24.0, (24, 1)), (25.0, (25, 1)), (29.97, (30000, 1001)), (30.0, (30, 1)), (50.0, (50, 1)),
          (59.94, (60000, 1001)), (60.0, (60, 1))]
ESIK = 12                                                     # «Editörün Kamera Dili»: sert değişim kesime 12 kareden yakınsa oraya
KOD = {'1080p': dict(W=1920, H=1080, crf=20, maxrate='12M', bufsize='24M', ara_crf=14),
       '4K': dict(W=3840, H=2160, crf=18, maxrate='45M', bufsize='90M', ara_crf=16)}
ASCII = str.maketrans('çğıöşüÇĞİÖŞÜâîûÂÎÛ', 'cgiosuCGIOSUaiuAIU')


def ayar(v): return joku(v.k('birlestir_ayar.json')) or {}
def is_(v, *ad):
    """kurgu/birlestir_is altındaki yol; klasörü kurulur."""
    p = os.path.join(v.kurgu, 'birlestir_is', *ad)
    os.makedirs(os.path.dirname(p) if ad else p, exist_ok=True); return p
def kayit(v): return joku(is_(v, 'kayit.json'), {'surumler': []})
def fmt(t): return f"{int(t // 60)}:{t % 60:04.1f}"
def video_adi(v): return re.sub(r'[^A-Za-z0-9]+', '_', nfc(v.cikti_ad).translate(ASCII)).strip('_') or v.id


def akis_renkli(v):
    d = joku(os.path.join(v.klasor, 'durum.json'), {}) or {}
    return (d.get('akis') or {}).get('renkli') or {}


def kamera_kaynagi(v, A, kam, varsayilan=None):
    """bir kameranın görüntü kaynağı: ayardaki dosya, yoksa Murathan'ın renkli dosyası (akış kaydı), yoksa ham kesimin kesilmiş dosyası.
    Ayarda «kaynak» varsayılan kameranın, «kaynaklar» {kamera: yol} adı geçen kameranın dosyasıdır."""
    d = (A.get('kaynaklar') or {}).get(kam) or (A.get('kaynak') if kam == (varsayilan or v.ana['ad']) else None)
    if d: return yol_coz(d if os.path.isabs(d) else v.k(d)), 'ayar'
    r = akis_renkli(v).get(kam)
    if r and os.path.exists(yol_coz(r)): return yol_coz(r), 'renkli'
    try:
        import akis
        r = akis.renkli_bul(v).get(kam)
        if r: return r, 'renkli'
    except Exception: pass
    return v.cikti(v.kam(kam)['etiket']), 'kesilmiş'


def berk_kaynagi(v, A): return kamera_kaynagi(v, A, v.ana['ad'])


def plan_hizi(P, bilgi):
    """planın kare hızı (pay, payda): kaynağınki plana uyuyorsa o; uymuyorsa (renkli dosya başka hızda dışa aktarılmış) planın hızının kesri."""
    f = float(P.get('fps') or bilgi['fn'] / bilgi['fd'])
    if abs(bilgi['fn'] / bilgi['fd'] - f) <= 0.01: return bilgi['fn'], bilgi['fd']
    for h, kesir in HIZLAR:
        if abs(h - f) <= 0.01: return kesir
    return int(round(f * 1000)), 1000


def kam_ayari(A, kam=None):
    """kamera ayarı: ayardaki «kamera», üstüne o kameraya özel «kameralar» {kamera: {...}}."""
    d = dict(A.get('kamera') or {}); d.update((A.get('kameralar') or {}).get(kam) or {}); return K.ayar(d)


def slayt_izi(v, P, hata):
    """plandaki slayt izi, dosyaları ve parmaklarıyla (parmak boyut ve tarihe göre saklanır: her çağrıda 290 görsel okunmasın)."""
    import duzen
    out = []; sak_yol = is_(v, 'slayt_parmak.json'); sak = joku(sak_yol, {}) or {}; degisti = False
    for x in P.get('slaytlar') or []:
        yol = yol_coz(x['dosya'] if os.path.isabs(x['dosya']) else v.k(os.path.join('slaytlar', x['dosya'])))
        if not os.path.exists(yol): hata.append(f"slayt dosyası yok: {x['dosya']} (kurgu/slaytlar)"); continue
        if x.get('tur') and x['tur'] not in duzen.TUR: hata.append(f"slayt {x['dosya']}: bilinmeyen geçiş {x['tur']}"); continue
        st = os.stat(yol); anahtar = os.path.basename(yol); iz = [st.st_size, int(st.st_mtime)]
        if (sak.get(anahtar) or [None])[:2] != iz: sak[anahtar] = iz + [parmak(yol)]; degisti = True
        d = dict(f=int(x['f']), dosya=yol, parmak=sak[anahtar][2])
        for a in ('tur', 'no', 'bant', 'zoom', 'cx'):
            if x.get(a) is not None: d[a] = x[a]
        out.append(d)
    if degisti: jyaz(sak_yol, sak)
    for a, b in zip(out[:-1], out[1:]):
        if b['f'] <= a['f']: hata.append(f"slayt izi sıralı değil: {os.path.basename(b['dosya'])} ({b['f']}. kare)")
    return out


def ses_kaynagi(v, A):
    if A.get('ses'): return yol_coz(A['ses'] if os.path.isabs(A['ses']) else v.k(A['ses']))
    return v.cikti_ses()


def dosya_bul(v, A, oge_id, cz, uzanti):
    """sahne klibi (zeminli: .mp4/.mov, kurgu/sahneler) ya da katman (saydam: .webm/.mov, kurgu/katmanlar)."""
    d = (A.get('dosyalar') or {}).get(f'{oge_id}_4K' if cz == '4K' else oge_id)
    if d: return yol_coz(d if os.path.isabs(d) else v.k(d))
    klasor = v.k('sahneler' if uzanti == 'mp4' else 'katmanlar')
    adlar = ([f'{oge_id}_4K', f'{oge_id}_4k'] if cz == '4K' else [oge_id, f'{oge_id}_1080p'])
    uz = ['mp4', 'mov'] if uzanti == 'mp4' else ['webm', 'mov']
    for a in adlar:
        for u in uz:
            p = os.path.join(klasor, f'{a}.{u}')
            if os.path.exists(p): return p
    return None


def kucuk_parmak(*x):
    """tarifin parmağı (dosya değil, değerler): JSON'a çevrilip özetlenir."""
    return parmak(json.loads(json.dumps(list(x), default=str)))


# ------------------------------------------------------------------ tarif
def tarif(v, cz='1080p', yer_tutucu=False):
    """planı, ayarı ve dosyaları birleştirip çizim tarifini çıkarır. Dönüş: T (dict); T['hata'] doluysa çizilmez."""
    P = joku(v.k('plan.json')); A = ayar(v)
    if not P: raise RuntimeError('plan.json yok (harita motoru: harita.py plan)')
    hata, uyari = [], []
    # kameralar: plandaki her kameranın kendi kaynağı (tek kameralı videoda yalnız ana kamera)
    adlar = [k['ad'] for k in v.kameralar]; vk = P.get('kamera') or v.ana['ad']
    kullanilan = sorted({s.get('kam') or vk for s in P['sira'] if s['tip'] in ('berk', 'split', 'yank')}) or [vk]
    if vk not in kullanilan: vk = kullanilan[0]
    KY = {}
    for ad in kullanilan:
        if ad not in adlar: raise RuntimeError(f"plandaki kamera ham.json'da yok: {ad} (kameralar: {', '.join(adlar)})")
        yol, nereden = kamera_kaynagi(v, A, ad, vk)
        if not os.path.exists(yol): raise RuntimeError(f"{'Berk' if len(kullanilan) == 1 else ad + ' kamerasının'} kaynağı yok: {yol}")
        KY[ad] = dict(ad=ad, yol=yol, nereden=nereden, bilgi=berk.kaynak_bilgisi(yol))
        ky = (A.get('kaynak_kaydirma') or {}).get(ad)                      # kaynağın başından atlanan kareler (30 Kas 2026)
        if ky:
            if KY[ad]['bilgi']['kare'] != int(ky['dosya_kare']):
                hata.append(f"{ad}: kaynak_kaydirma {ky['dosya_kare']} karelik dosya için yazılmış, kaynak {KY[ad]['bilgi']['kare']} kare (dosya değişmiş)")
            else:
                KY[ad]['bilgi'] = berk.kaydir(KY[ad]['bilgi'], int(ky['kare']))
                uyari.append(f"{ad}: kaynağın ilk {int(ky['kare'])} karesi atlanıyor (kaynak_kaydirma)")
    kaynak, nereden, b = KY[vk]['yol'], KY[vk]['nereden'], KY[vk]['bilgi']
    FN, FD = plan_hizi(P, b); fps = FN / FD
    c = KOD[cz]; W, H = c['W'], c['H']
    N = int(P['kare'])
    for ad, x in KY.items():
        kb = x['bilgi']; fs = kb['fn'] / kb['fd']; on = '' if len(KY) == 1 else f'{ad}: '
        x['oran'] = None if abs(fs - fps) <= 0.01 else (kb['fn'] * FD) / (kb['fd'] * FN)
        gerek = berk.kare_no(N - 1, x['oran']) + 1
        if x['oran'] is not None:
            uyari.append(f"{on}kaynak {fs:.3f} kare/sn, plan {fps:.3f}: her plan karesi kaynaktaki karşılığından alınır (oran {x['oran']:.4f})")
        if kb['kare'] < gerek: hata.append(f"{on}kaynak {kb['kare']} kare, plan {N} kare" + (f' ({gerek} kaynak karesi gerekir)' if x['oran'] else '') + ': kaynak kısa')
        elif kb['kare'] > gerek + (1 if x['oran'] is None else int(math.ceil(x['oran'])) + 1):
            uyari.append(f"{on}kaynak {kb['kare']} kare, plan {N}: fazlası kullanılmaz ({x['nereden']} dosya kesilmiş videodan uzun mu?)")
        if cz == '4K' and kb['IW'] < 3840: hata.append(f"{on}kaynak {kb['IW']}x{kb['IH']}: 4K çizilemez")
        x['parmak'] = parmak(x['yol']) + (f"+{kb['kaydirma']}" if kb.get('kaydirma') else '')
    kam = kam_ayari(A, vk)
    s_kat = berk.ornekleme(kam['z0'], W, b['IW'])
    SP = A.get('split') or {}
    B = int(round(float(A.get('bolum_sn', 60)) * fps)); L = int(round(float(A.get('parca_sn', 10)) * fps))
    h = joku(v.k('harita.json')) or {}; ne = {o.get('id'): o.get('ne') or '' for o in h.get('ogeler', [])}

    # sıra: süreklilik, sahne dosyaları
    sira = []; f = 0
    for s in P['sira']:
        if s['f0'] != f: hata.append(f"{s['id']}: {s['f0']}. karede başlıyor, önceki {f}. karede bitiyor")
        f = s['f1']; n = s['f1'] - s['f0']
        d = dict(id=s['id'], tip=s['tip'], f0=s['f0'], f1=s['f1'])
        if s['tip'] == 'berk':
            d['s0'] = s.get('s0', s['f0'])
            if s.get('kam'):                                           # açı izinden gelen şerit: kendi kamerası, gerekiyorsa kendi ayarı
                d['kam'] = s['kam']
                if kam_ayari(A, s['kam']) != kam: d['kamera'] = kam_ayari(A, s['kam'])
            if n < ESIK and 0 < s['f0'] and s['f1'] < N: uyari.append(f"{s['id']}: Berk {n} kare görünüyor (12 kareden kısa)")
        elif s['tip'] == 'split':
            d['kam'] = s.get('kam') or vk; ks = SP.get(d['kam']) or {}
            d['z'] = float(s.get('z') or ks.get('z') or 1.0); d['yuz_y'] = float(s.get('yuz_y') or ks.get('yuz_y') or 0.30)
            a_ = d['z'] * H / KY[d['kam']]['bilgi']['IH']
            if a_ > 1.0 + 1e-6: uyari.append(f"{s['id']}: split kadrajı kaynağı {a_:.2f} kat büyütüyor (z {d['z']}); görüntü yumuşar")
        elif s['tip'] == 'slayt': pass
        elif s['tip'] == 'yank':                                       # yan kadraj: Berk sağda (yüz izlenir), sol taraf metne ayrılır
            d['kam'] = s.get('kam') or vk
            for a_, v_ in YANK.items(): d[a_] = s.get(a_, v_) if s.get(a_) is not None else v_
            if d['z'] < 1.0: hata.append(f"{s['id']}: yan kadrajın yakınlığı (z {d['z']}) 1'den küçük olamaz")
            a_ = d['z'] * W / KY[d['kam']]['bilgi']['IW']
            if a_ > 1.0 + 1e-6: uyari.append(f"{s['id']}: yan kadraj kaynağı {a_:.2f} kat büyütüyor (z {d['z']}); görüntü yumuşar")
        else:
            p = dosya_bul(v, A, s['id'], cz, 'mp4')
            if p is None and cz == '4K' and dosya_bul(v, A, s['id'], '1080p', 'mp4'):
                hata.append(f"{s['id']}: yalnız 1080p klibi var; 4K'da büyütülmez, 4K yeniden çizilmeli")
            if p is None:
                d['yer'] = True; d['ne'] = ne.get(s['id']) or ne.get(re.sub(r'[a-z]$', '', s['id']), '')
                (uyari if yer_tutucu else hata).append(f"{s['id']} ({s['tip']}, {fmt(s['f0'] / fps)}): klip yok" + (', yer tutucu' if yer_tutucu else ''))
            else:
                kb = berk.kaynak_bilgisi(p); d['dosya'] = p; d['parmak'] = parmak(p)
                d['kaynak_kare'] = kb['kare']
                if (kb['IW'], kb['IH']) != (W, H):
                    if kb['IW'] < W: hata.append(f"{s['id']}: klip {kb['IW']}x{kb['IH']}, {W}x{H} gerekiyor (büyütülmez)")
                    else: d['olcekle'] = True; uyari.append(f"{s['id']}: klip {kb['IW']}x{kb['IH']}, {W}x{H}'e küçültülür")
                if abs(kb['fn'] / kb['fd'] - fps) > 0.01: d['fps'] = True; uyari.append(f"{s['id']}: klip {kb['fn']}/{kb['fd']} kare/sn, {fps:.3f}'e çevrilir")
                if kb['aralik'] in ('pc', 'jpeg'): d['aralik'] = True
                if (kb['pix_fmt'] or '').startswith(('rgb', 'bgr', 'gbr', 'argb', 'abgr', 'ya', 'gray')): d['rgb'] = True
                kf = kb['fn'] / kb['fd']                               # kare hızı farklıysa süre karşılaştırılır (fps süzgeci süreyi korur)
                kare = kb['kare'] if abs(kf - fps) <= 0.01 else int(round(kb['kare'] * fps / kf))
                eksik = n - kare
                if eksik > 3: hata.append(f"{s['id']}: klip {kare} kare ({kare / fps:.2f} sn), planda {n} kare")
                elif eksik > 0: d['uzat'] = eksik; uyari.append(f"{s['id']}: klip {eksik} kare kısa, son kare tutulur")
                elif eksik < -3: uyari.append(f"{s['id']}: klip {-eksik} kare uzun, sonu kesilir")
            if A.get('suzgec', {}).get(s['id']): d['suzgec'] = A['suzgec'][s['id']]
        sira.append(d)
    if f != N: hata.append(f'sıra {f}. karede bitiyor, plan {N} kare')
    berkler = [s for s in sira if s['tip'] == 'berk']
    def berk_icinde(a, b_=None):
        return next((s for s in berkler if s['f0'] <= a < s['f1'] and (b_ is None or b_ <= s['f1'])), None)

    # anlık zoom: Berk'in görünmediği yerde olmaz; kesime ya da şeridin sonuna 12 kareden yakın sınır oraya taşınır
    kesimler = sorted(set(int(x) for x in P.get('kaynak_kesimleri', [])))
    zoom = []
    for a, b_ in [tuple(z) for z in P.get('zoom', [])] + [tuple(z) for z in A.get('zoom_ekle', [])]:
        if [a, b_] in A.get('zoom_kaldir', []): continue
        s = berk_icinde(a)
        if s is None: uyari.append(f'zoom {a}–{b_}: Berk görünmüyor, atlandı'); continue
        a0, b0 = a, b_
        yakin = [c for c in kesimler if s['f0'] < c < s['f1'] and abs(c - a) <= ESIK]
        if yakin: a = min(yakin, key=lambda c: abs(c - a))
        if b_ > s['f1'] or s['f1'] - b_ <= ESIK: b_ = s['f1']
        else:
            yakin = [c for c in kesimler if a < c < s['f1'] and abs(c - b_) <= ESIK]
            if yakin: b_ = min(yakin, key=lambda c: abs(c - b_))
        if (a, b_) != (a0, b0): uyari.append(f'zoom {a0}–{b0} → {a}–{b_} (kesime ya da şeridin sonuna taşındı)')
        if a - s['f0'] < round(fps): uyari.append(f"zoom {a}–{b_}: tam ekrandan 1 sn'den önce giriyor ({s['id']})")
        zoom.append([a, b_])

    # katmanlar (alt metin): tek bir Berk şeridinin içinde
    ust = []
    for u in P.get('ust', []):
        p = dosya_bul(v, A, u['id'], cz, 'webm')
        if berk_icinde(u['f0'], u['f1']) is None and not any(s['tip'] in ('yank', 'split') and s['f0'] <= u['f0'] and u['f1'] <= s['f1'] for s in sira):
            uyari.append(f"{u['id']}: katman tek bir Berk şeridinin içinde değil")
        if any(a < u['f1'] and u['f0'] < b_ for a, b_ in zoom): uyari.append(f"{u['id']}: anlık zoom alt metinle çakışıyor")
        if p is None:
            (uyari if yer_tutucu else hata).append(f"{u['id']} (alt metin, {fmt(u['f0'] / fps)}): katman yok" + (', atlandı' if yer_tutucu else ''))
            continue
        kb = berk.kaynak_bilgisi(p); oran = W / 1920; kf = kb['fn'] / kb['fd']
        kare = kb['kare'] if abs(kf - fps) <= 0.01 else int(round(kb['kare'] * fps / kf))
        ust.append(dict(id=u['id'], f0=u['f0'], f1=u['f1'], x=int(round(u.get('x', 0) * oran)), y=int(round(u.get('y', 700) * oran)),
                        dosya=p, parmak=parmak(p), kare=kare, vp9=p.endswith('.webm'), fps=abs(kf - fps) > 0.01))
        if kare < u['f1'] - u['f0']: uyari.append(f"{u['id']}: katman {kare} kare, planda {u['f1'] - u['f0']}")

    # slayt izi (split ve tam ekran slayt)
    slaytlar = slayt_izi(v, P, hata)
    slaytli = [s for s in sira if s['tip'] in ('split', 'slayt')]
    for s in sira:                                                 # yan kadrajın katmanı (liste, panel) yoksa parça yine çizilir ama boş kalır
        if s['tip'] == 'yank' and not any(u['id'] == s['id'] for u in ust): uyari.append(f"{s['id']}: yan kadrajın metin katmanı yok")
    if slaytli and not slaytlar: hata.append('planda split ya da tam ekran slayt var ama slayt izi boş (harita taslağı: slaytlar)')
    elif slaytli and slaytlar[0]['f'] > slaytli[0]['f0']: uyari.append(f"{slaytli[0]['id']}: ilk slayt {slaytlar[0]['f']}. karede giriyor, parça {slaytli[0]['f0']}. karede başlıyor")

    ses = ses_kaynagi(v, A)
    if not os.path.exists(ses): hata.append(f'ses yok: {ses}')
    T = dict(surum=SURUM, video=v.id, cz=cz, W=W, H=H, FN=FN, FD=FD, N=N, B=B, L=L, kaynak=kaynak, nereden=nereden,
             kaynaklar=KY, varsayilan=vk, kesimler=kesimler, slaytlar=slaytlar, izle=bool(P.get('izle')), split_oran=float(SP.get('oran') or 0.40),
             yollar={}, iz_hazir=False,
             kaynak_bilgi=b, kaynak_parmak=KY[vk]['parmak'], kamera=kam, s=s_kat, zoom=zoom, sira=sira, ust=ust,
             ses=ses, ses_parmak=parmak(ses) if os.path.exists(ses) else None, ses_kazanc_db=A.get('ses_kazanc_db'),
             ses_sinir=float(A.get('ses_sinir', 0.79)), ses_hedef=float(A.get('ses_hedef_lufs', -14)), kod=c,
             onizleme=A.get('onizleme'), hata=hata, uyari=uyari, yer=[s['id'] for s in sira if s.get('yer')])
    T['devir'] = [dict(id=s['id'], **K.devir(s['f0'], onceki['s0'], zoom, fps, onceki.get('kamera') or kam))
                  for onceki, s in zip(sira, sira[1:]) if s['tip'] == 'yan' and onceki['tip'] == 'berk']
    zaman, n_cikis = zaman_kur(v, A, T, hata, uyari)
    if zaman is not None: T['zaman'] = zaman; T['N_kaynak'] = N; T['N'] = n_cikis
    return T


# ------------------------------------------------------------------ zaman çizgisi (5 Ara 2026)
def zaman_kur(v, A, T, hata, uyari):
    """çıkışın zaman çizgisi: ayardaki kapsam [a, b] ve eklemeler [{id, kare, sure, slayt, gecis}]. Dönüş: (None, N) ya da
    ([{tur: 'kaynak', a, b, o} | {tur: 'ekleme', id, n, o, kare, slayt | dosya, parmak, gecis, ...}], çıkışın kare sayısı);
    a, b planın (kaynağın) kareleri, o çıkıştaki başlangıç karesi."""
    N = T['N']; kp = A.get('kapsam'); ek = A.get('eklemeler') or []
    if not kp and not ek: return None, N
    a0, b0 = (int(kp[0]), int(kp[1])) if kp else (0, N)
    if not (0 <= a0 < b0 <= N): hata.append(f'kapsam {a0}–{b0}: planın {N} karesinin içinde olmalı'); return None, N
    import duzen
    W, H = T['W'], T['H']; fps = T['FN'] / T['FD']; out, o, f = [], 0, a0
    for e in sorted(ek, key=lambda x: int(x['kare'])):
        k, n = int(e['kare']), int(e['sure'])
        if not (a0 <= k <= b0): hata.append(f"ekleme {e['id']}: {k}. kare kapsamın ({a0}–{b0}) dışında"); continue
        if k < f: hata.append(f"ekleme {e['id']}: {k}. kare bir önceki eklemeyle çakışıyor"); continue
        if n <= 0: hata.append(f"ekleme {e['id']}: süre {n} kare"); continue
        if k > f: out.append(dict(tur='kaynak', a=f, b=k, o=o)); o += k - f; f = k
        d = dict(tur='ekleme', id=e['id'], n=n, o=o, kare=k)
        if e.get('slayt'):
            yol = yol_coz(e['slayt'] if os.path.isabs(e['slayt']) else v.k(os.path.join('slaytlar', e['slayt'])))
            if not os.path.exists(yol): hata.append(f"ekleme {e['id']}: slayt yok: {e['slayt']} (kurgu/slaytlar)")
            else: d.update(slayt=yol, parmak=parmak(yol))
            if e.get('gecis'):
                if e['gecis'] not in duzen.TUR: hata.append(f"ekleme {e['id']}: bilinmeyen geçiş {e['gecis']}")
                else: d['gecis'] = e['gecis']
        else:
            p = dosya_bul(v, A, e['id'], T['cz'], 'mp4')
            if p is None:
                hata.append(f"ekleme {e['id']}: klip yok (kurgu/sahneler/{e['id']}{'_4K' if T['cz'] == '4K' else ''}.mp4)")
            else:
                kb = berk.kaynak_bilgisi(p); d.update(dosya=p, parmak=parmak(p))
                if (kb['IW'], kb['IH']) != (W, H):
                    if kb['IW'] < W: hata.append(f"ekleme {e['id']}: klip {kb['IW']}x{kb['IH']}, {W}x{H} gerekiyor (büyütülmez)")
                    else: d['olcekle'] = True
                if kb['aralik'] in ('pc', 'jpeg'): d['aralik'] = True
                if (kb['pix_fmt'] or '').startswith(('rgb', 'bgr', 'gbr', 'argb', 'abgr', 'ya', 'gray')): d['rgb'] = True
                kf = kb['fn'] / kb['fd']; kare = kb['kare'] if abs(kf - fps) <= 0.01 else int(round(kb['kare'] * fps / kf))
                if n - kare > 3: hata.append(f"ekleme {e['id']}: klip {kare} kare, {n} gerekiyor")
                elif n - kare > 0: d['uzat'] = n - kare
        out.append(d); o += n
    if b0 > f: out.append(dict(tur='kaynak', a=f, b=b0, o=o)); o += b0 - f
    uyari.append('zaman çizgisi: ' + ' + '.join(f"plan {z['a']}–{z['b']}" if z['tur'] == 'kaynak' else f"{z['id']} ({z['n']} kare)" for z in out)
                 + f' = {o} kare ({fmt(o / fps)}); kesit saniyeleri ve ses çıkışın zamanında')
    return out, o


def zaman_parcalari(T, o0, o1):
    """çıkışın [o0, o1) aralığı: [('kaynak', z, a, b)] planın kareleri ya da [('ekleme', z, c0, c1)] eklemenin kendi kareleri."""
    out = []
    for z in T['zaman']:
        n = z['b'] - z['a'] if z['tur'] == 'kaynak' else z['n']
        x0, x1 = max(o0, z['o']), min(o1, z['o'] + n)
        if x0 >= x1: continue
        if z['tur'] == 'kaynak': out.append(('kaynak', z, z['a'] + x0 - z['o'], z['a'] + x1 - z['o']))
        else: out.append(('ekleme', z, x0 - z['o'], x1 - z['o']))
    return out


def kaynak_parcalari(T, k0, k1):
    """parcalar, zaman çizgisini bilerek: zaman çizgili videoda [k0, k1) çıkışın zamanıdır."""
    if not T.get('zaman'): return parcalar(T, k0, k1)
    return [x for t_, z, a, b in zaman_parcalari(T, k0, k1) if t_ == 'kaynak' for x in parcalar(T, a, b)]


def iz_aralik(v, T, k0, k1, butce=None, log=None, hazirla=True):
    """iz_uygula, zaman çizgisini bilerek: zaman çizgili videoda [k0, k1) çıkışın zamanıdır, kaynak parçalarına bölünür."""
    if not T.get('zaman'): return iz_uygula(v, T, k0, k1, butce, log, hazirla)
    for t_, z, a, b in zaman_parcalari(T, k0, k1):
        if t_ == 'kaynak' and not iz_uygula(v, T, a, b, butce, log, hazirla): return False
    return True


def izgara(T):
    """kare süresi tam milisaniye değil mi (29,97; 30; 24): katman hizası düzeltmesi bu videolarda görüntüyü değiştirir."""
    return (1000 * T['FD']) % T['FN'] != 0


def tarif_parmak(T, k0, k1):
    """sürümün tarifi: dosyaların yolu değil içeriği (Mac'in kendisinde ve VM'inde aynı parmak)."""
    yolsuz = lambda d: {a: b for a, b in d.items() if a not in ('dosya', 'kaynak_kare')}
    d = dict(surum=SURUM, sira=[yolsuz(s) for s in T['sira']], zoom=T['zoom'], ust=[yolsuz(u) for u in T['ust']],
             kaynak=T['kaynak_parmak'], kam=T['kamera'], ses=T['ses_parmak'], kz=T['ses_kazanc_db'], sinir=T['ses_sinir'],
             hedef=T['ses_hedef'], cz=T['cz'], k=[k0, k1])
    # çok kameralı ve slaytlı videonun ekleri (tek kameralı videonun parmağı eskisiyle aynı kalır)
    ek = {ad: [x['parmak'], x['oran']] for ad, x in T['kaynaklar'].items() if ad != T['varsayilan'] or x['oran'] is not None}
    if ek: d['kaynaklar'] = ek; d['okuyucu'] = OKUYUCU
    if T['slaytlar']: d['slaytlar'] = [yolsuz(x) for x in T['slaytlar']]; d['split_oran'] = T['split_oran']
    # katman hizası (bolum_tarifi): kare süresi tam milisaniye olmayan videoda (29,97; 30; 24) görüntü değişir, sürüm yenilenir;
    # 25 karelik videoda görüntü aynı kaldığı için parmak da eskisiyle aynı kalır
    if T['ust'] and izgara(T): d['katman_hiza'] = 2
    if T.get('zaman'): d['zaman'] = [{a_: b_ for a_, b_ in z.items() if a_ not in ('dosya', 'slayt')} for z in T['zaman']]
    return kucuk_parmak(d)


def denetim_yaz(v, T):
    fps = T['FN'] / T['FD']
    s = [f"# {v.id} · birleştirme tarifi {T['cz']} ({simdi()})", '']
    for ad, x in T['kaynaklar'].items():
        kb = x['bilgi']; etiket = 'Berk kaynağı' if len(T['kaynaklar']) == 1 else f'{ad} kamerası'
        s.append(f"{etiket} ({x['nereden']}): {x['yol']} · {kb['IW']}x{kb['IH']}, {kb['kare']} kare, {kb['fn'] / kb['fd']:.3f} kare/sn")
    s += [f"Plan: {len(T['sira'])} parça, {T['N']} kare ({fmt(T['N'] / fps)}), {len(T['zoom'])} anlık zoom, {len(T['ust'])} katman; "
          f"kamera px {T['kamera']['px']} py {T['kamera']['py']} z0 {T['kamera']['z0']} zoom ×{T['kamera']['zoom']}"]
    if len(T['kaynaklar']) > 1 or T['slaytlar']:
        sn = {}
        for x in T['sira']:
            ad = x.get('kam') or T['varsayilan'] if x['tip'] == 'berk' else (f"split ({x['kam']})" if x['tip'] == 'split' else
                                                                           f"yan kadraj ({x['kam']})" if x['tip'] == 'yank' else x['tip'])
            sn[ad] = sn.get(ad, 0) + (x['f1'] - x['f0']) / fps
        s.append('Açılar: ' + ', '.join(f'{k} {x:.0f} sn' for k, x in sn.items()) + f"; slayt izi {len(T['slaytlar'])} giriş; split sütunu %{T['split_oran'] * 100:.0f}")
    s.append('')
    if T['hata']: s += ['## Çizimi durduranlar'] + [f'- {x}' for x in T['hata']] + ['']
    if T['uyari']: s += ['## Uyarılar'] + [f'- {x}' for x in T['uyari']] + ['']
    if T['devir']: s += ['## Kadrajı devralan sahneler (yan metin kitine)'] + [f"- {d['id']}: {d}" for d in T['devir']] + ['']
    open(v.k('birlestir_denetim.txt'), 'w').write('\n'.join(s) + '\n')


# ------------------------------------------------------------------ parçalar
def parcalar(T, k0, k1):
    """[k0, k1) aralığının çizim birimleri, bölüm sınırlarında bölünmüş: ('berk'|'split'|'slayt', sira, a, b) / ('klip'|'yer', sira, a, b)."""
    out = []
    for s in T['sira']:
        a, b = max(s['f0'], k0), min(s['f1'], k1)
        if a >= b: continue
        sinir = sorted({a, b} | {x for x in range((a // T['B'] + 1) * T['B'], b, T['B'])})
        for x, y in zip(sinir[:-1], sinir[1:]):
            if s['tip'] in CIZILEN:
                for q in range(x, y, T['L']): out.append((s['tip'], s, q, min(q + T['L'], y)))
            else: out.append(('yer' if s.get('yer') else 'klip', s, x, y))
    return out


def berk_parca_adi(T, s, a, b): return f"{s['id']}_{a:06d}_{b:06d}"


def duzen_al(T):
    """slaytların yerleşimi (duzen.Duzen); ilk istendiğinde kurulur."""
    if T.get('_duzen') is None:
        import duzen
        T['_duzen'] = duzen.Duzen(T['slaytlar'], T['W'], T['H'], T['FN'] / T['FD'], oran=T['split_oran'])
    return T['_duzen']


def slayt_ozeti(T, a, b):
    """[a, b) karelerinde görünen slaytların özeti (parça parmağına girer)."""
    S = T['slaytlar']
    return [[S[i]['f'], S[i]['parmak']] + [S[i].get(x) for x in ('tur', 'bant', 'zoom', 'cx')] for i in duzen_al(T).gorunen(a, b)]


def yol_ozeti(T, s, a, b):
    """split sütununun [a, b) karelerindeki yüz yolu (0,1 piksele yuvarlı); iz hazır değilse None."""
    y = T['yollar'].get(s['id'])
    if y is None: return None
    i, j = a - s['f0'], b - s['f0']
    return [[round(float(x), 1) for x in y[0][i:j]], [round(float(x), 1) for x in y[1][i:j]]]


def yank_plani(T, s):
    """yan kadraj parçasının kare kare kadrajı. Dönüş: (kadraj(f) -> (a, x0, y0, sol), özet). Yüz izi hazır değilse (None, None).
    Hedef kadraj yüzü (fx, fy) noktasında tutar. Komşusu aynı kameranın Berk şeridiyse giriş ve çıkış o şeridin kadrajından
    rampayla olur (Ajan'ın yan metin rampaları); komşu başka açıysa parça doğrudan yan kadrajda başlar ve biter."""
    y = T['yollar'].get(s['id'])
    if y is None: return None, None
    cx, cy = y; i = next(j for j, x in enumerate(T['sira']) if x['id'] == s['id'])
    kb = T['kaynaklar'][s['kam']]['bilgi']; IW, IH = kb['IW'], kb['IH']; W, H = T['W'], T['H']; fps = T['FN'] / T['FD']
    a_t = s['z'] * W / IW

    def hedef(f):
        j = min(max(f - s['f0'], 0), len(cx) - 1)
        return (a_t, min(max(0.0, float(cx[j]) - s['fx'] * W / a_t), IW - W / a_t), min(max(0.0, float(cy[j]) - s['fy'] * H / a_t), IH - H / a_t))

    def serit(b, f):                                              # komşu Berk şeridinin f karesindeki kadrajı
        kam = b.get('kamera') or T['kamera']; z = K.olcek(f, b['s0'], T['zoom'], fps, kam); x0, y0 = K.kadraj(z, kam, IW, IH)
        return (z * W / IW, x0, y0)
    komsu = lambda b: b is not None and b['tip'] == 'berk' and (b.get('kam') or T['varsayilan']) == s['kam']
    once = sonra = None; n_in = n_out = 0; n = s['f1'] - s['f0']
    if s['giris'] > 0 and i > 0 and komsu(T['sira'][i - 1]):
        once = serit(T['sira'][i - 1], s['f0'] - 1); n_in = min(int(round(s['giris'] * fps)), n // 2)
    if s['cikis'] > 0 and i + 1 < len(T['sira']) and komsu(T['sira'][i + 1]):
        sonra = serit(T['sira'][i + 1], s['f1']); n_out = min(int(round(s['cikis'] * fps)), n // 2)

    def ara(k0, k1, p):                                           # ölçek ve kadrajın merkezi doğrusal
        a = k0[0] + (k1[0] - k0[0]) * p
        mx = (k0[1] + W / (2 * k0[0])) + ((k1[1] + W / (2 * k1[0])) - (k0[1] + W / (2 * k0[0]))) * p
        my = (k0[2] + H / (2 * k0[0])) + ((k1[2] + H / (2 * k1[0])) - (k0[2] + H / (2 * k0[0]))) * p
        return a, min(max(0.0, mx - W / (2 * a)), IW - W / a), min(max(0.0, my - H / (2 * a)), IH - H / a)

    def kadraj(f):
        h = hedef(f); p = 1.0
        if once is not None and f < s['f0'] + n_in:
            p = berk.egri((f - s['f0'] + 1) / n_in, *s['giris_egri']); h = ara(once, h, p)
        elif sonra is not None and f >= s['f1'] - n_out:
            p = 1.0 - berk.egri((f - (s['f1'] - n_out) + 1) / n_out, *s['cikis_egri']); h = ara(sonra, h, p)
        return h[0], h[1], h[2], s['sol'] * p
    yuv = lambda k: None if k is None else [round(float(x), 3) for x in k]
    return kadraj, dict(once=yuv(once), sonra=yuv(sonra), n_in=n_in, n_out=n_out)


def berk_parca_parmak(T, s, a, b):
    """çizilen parçanın parmağı (Berk şeridi, split, slayt, yan kadraj). Yüz izi hazır değilse split ve yan kadrajda None."""
    ortak_ = dict(a=a, b=b, W=T['W'], H=T['H'], crf=T['kod']['ara_crf'], fps=[T['FN'], T['FD']])
    if s['tip'] == 'slayt':
        return kucuk_parmak(dict(surum=SURUM, tip='slayt', slayt=slayt_ozeti(T, a, b), **ortak_))
    KY = T['kaynaklar'][s.get('kam') or T['varsayilan']]
    if s['tip'] == 'yank':
        yol = yol_ozeti(T, s, a, b); _, ozet = yank_plani(T, s)
        if yol is None: return None
        return kucuk_parmak(dict(surum=SURUM, tip='yank', kaynak=KY['parmak'], oran=KY['oran'], yol=yol, plan=ozet, okuyucu=OKUYUCU,
                                 ayar={x: s[x] for x in YANK}, f=[s['f0'], s['f1']], **ortak_))
    if s['tip'] == 'split':
        yol = yol_ozeti(T, s, a, b)
        if yol is None: return None
        return kucuk_parmak(dict(surum=SURUM, tip='split', kaynak=KY['parmak'], oran=KY['oran'], z=s['z'], yuz_y=s['yuz_y'], yol=yol,
                                 slayt=slayt_ozeti(T, a, b), sutun=duzen_al(T).W, okuyucu=OKUYUCU, **ortak_))
    zl = [z for z in T['zoom'] if z[0] < b and a < z[1]]; kam = s.get('kamera') or T['kamera']
    d = dict(surum=SURUM, kaynak=KY['parmak'], s0=s['s0'], a=a, b=b, zoom=zl, kam=kam, W=T['W'], H=T['H'],
             s=berk.ornekleme(kam['z0'], T['W'], KY['bilgi']['IW']), crf=T['kod']['ara_crf'], fps=[T['FN'], T['FD']])
    if KY['oran'] is not None: d['oran'] = KY['oran']; d['okuyucu'] = OKUYUCU
    return kucuk_parmak(d)


def iz_uygula(v, T, k0, k1, butce=None, log=None, hazirla=True):
    """yüz izi gereken parçalara izi işler: split sütununun yolu; açı izli planda Berk şeridinin sabit noktası (yakınlaşmanın merkezi
    yüzün o şeritteki ortanca yeri). hazirla=False iken eksik iz hesaplanmaz. Dönüş: hepsi hazır mı."""
    gerek = [s for s in T['sira'] if s['f1'] > k0 and s['f0'] < k1 and (s['tip'] in ('split', 'yank') or (s['tip'] == 'berk' and T['izle']))]
    komsu = set()                                                  # yan kadraj rampayla girip çıkıyorsa komşu şeridin kadrajından devralır: onun izi de gerekir
    for i, s in enumerate(T['sira']):
        if s['tip'] != 'yank' or s not in gerek or not T['izle']: continue
        for j, acik in ((i - 1, s['giris'] > 0), (i + 1, s['cikis'] > 0)):
            if acik and 0 <= j < len(T['sira']) and T['sira'][j]['tip'] == 'berk' and (T['sira'][j].get('kam') or T['varsayilan']) == s['kam']: komsu.add(T['sira'][j]['id'])
    gerek += [s for s in T['sira'] if s['id'] in komsu and s not in gerek]
    if not gerek: T['iz_hazir'] = True; return True
    import numpy as np, iz as IZ
    fps = T['FN'] / T['FD']; izler = {}
    for s in gerek:
        ad = s.get('kam') or T['varsayilan']; KY = T['kaynaklar'][ad]
        if ad not in izler: izler[ad] = IZ.Iz(is_(v, f'iz_{ad}.json'), KY['yol'], KY['bilgi'], KY['oran'], KY['parmak'])
        if izler[ad].eksik(s['f0'], s['f1']):
            if not hazirla: return False
            if log: log(f"  yüz izi ({ad}): {s['id']}, {s['f0']}–{s['f1']}. kareler")
            if not izler[ad].hazirla(s['f0'], s['f1'], butce): return False
    secim = {ad: I.sec(T['kesimler']) for ad, I in izler.items()}
    for s in gerek:
        ad = s.get('kam') or T['varsayilan']; kb = T['kaynaklar'][ad]['bilgi']
        cx, cy, w = IZ.yol(secim[ad], T['kesimler'], s['f0'], s['f1'], fps)
        if np.isnan(cx).any():                                     # yüz hiç bulunamadı: kadrajın ortası
            cx = np.where(np.isnan(cx), kb['IW'] / 2, cx); cy = np.where(np.isnan(cy), kb['IH'] * 0.37, cy)
            T['uyari'].append(f"{s['id']}: yüz bulunamadı, kadraj ortada")
        if s['tip'] in ('split', 'yank'):
            T['yollar'][s['id']] = (cx, cy)
            s['iz'] = kucuk_parmak([round(float(x), 1) for x in cx], [round(float(x), 1) for x in cy])
        else:
            px = min(0.85, max(0.15, float(np.median(cx)) / kb['IW'])); py = min(0.70, max(0.15, float(np.median(cy)) / kb['IH']))
            s['kamera'] = dict(s.get('kamera') or T['kamera'], px=round(px, 3), py=round(py, 3))
    T['iz_hazir'] = True
    return True


def hiz(v, ad, varsayilan):
    return (joku(is_(v, 'hiz.json'), {}) or {}).get(f"{'mac' if MAC else 'vm'}_{ad}", varsayilan)


def hiz_yaz(v, ad, deger):
    d = joku(is_(v, 'hiz.json'), {}) or {}; k = f"{'mac' if MAC else 'vm'}_{ad}"
    d[k] = round(0.5 * d.get(k, deger) + 0.5 * deger, 2) if k in d else round(deger, 2); jyaz(is_(v, 'hiz.json'), d)


def berk_ciz(v, T, birimler, butce, log):
    """eksik parçaları çizer (Berk şeridi, split, slayt). Dönüş: (hepsi hazır mı, çizilen sayısı)."""
    klasor = os.path.dirname(is_(v, f"parca_{T['cz']}", 'x')); cizilen = 0; tamam = True; cz = T['cz']; crf = T['kod']['ara_crf']
    W, H, HIZ = T['W'], T['H'], (T['FN'], T['FD'])
    ilk = {'berk': 8.0 if cz == '1080p' else 2.5, 'split': 8.0 if cz == '1080p' else 2.5, 'slayt': 60.0 if cz == '1080p' else 15.0,
           'yank': 8.0 if cz == '1080p' else 2.5}
    ad_ = {'berk': 'Berk', 'split': 'split', 'slayt': 'slayt', 'yank': 'yan kadraj'}
    for tur, s, a, b in birimler:
        if tur not in CIZILEN: continue
        ad = berk_parca_adi(T, s, a, b); pm = berk_parca_parmak(T, s, a, b)
        if pm is None: raise RuntimeError(f'{ad}: yüz izi hazır değil')
        p, j = os.path.join(klasor, ad + '.mp4'), os.path.join(klasor, ad + '.json')
        r = joku(j)
        if r and r.get('parmak') == pm and os.path.exists(p): continue
        n = b - a; tahmin = n / hiz(v, f"{tur}_{cz}", ilk[tur]) + 4
        if not butce.yeter(tahmin + 5) and (cizilen or not butce.yeter(0.5 * tahmin)): tamam = False; break   # ilk parçaya yarı tahmin yeter
        if tur == 'slayt':
            yazilan, sure = berk.ciz_slayt(a, b, duzen_al(T), W, H, HIZ[0], HIZ[1], p, crf=crf)
        else:
            KY = T['kaynaklar'][s.get('kam') or T['varsayilan']]
            if tur == 'yank':
                kadraj, _ = yank_plani(T, s)
                yazilan, sure = berk.ciz_kadraj(KY['yol'], KY['bilgi'], a, b, kadraj, W, H, p, crf=crf, oran=KY['oran'], fps=HIZ, sol_duz=s['sol_duz'])
            elif tur == 'berk':
                yazilan, sure = berk.ciz(KY['yol'], KY['bilgi'], dict(s0=s['s0'], f0=a, f1=b), s.get('kamera') or T['kamera'], T['zoom'], W, H, p,
                                         crf=crf, oran=KY['oran'], fps=HIZ)
            else:
                cx, cy = T['yollar'][s['id']]; f0s = s['f0']
                yazilan, sure = berk.ciz_split(KY['yol'], KY['bilgi'], a, b, lambda f, cx=cx, cy=cy, f0s=f0s: (float(cx[f - f0s]), float(cy[f - f0s])),
                                               s['z'], duzen_al(T), W, H, p, crf=crf, oran=KY['oran'], fps=HIZ, yuz_y=s['yuz_y'])
        if yazilan != n or not os.path.exists(p): raise RuntimeError(f'{ad}: {yazilan}/{n} kare çizilebildi')
        jyaz(j, dict(parmak=pm, kare=n, sure=round(sure, 1), tarih=simdi())); cizilen += 1
        hiz_yaz(v, f"{tur}_{cz}", n / max(sure, 0.1))
        log(f"  {ad_[tur]} {ad}: {n} kare, {sure:.0f} sn")
    return tamam, cizilen


# ------------------------------------------------------------------ yer tutucu
YAZI_TIPLERI = ['/System/Library/Fonts/Supplemental/Arial Unicode.ttf', '/Library/Fonts/Arial Unicode.ttf',
                '/System/Library/Fonts/Supplemental/Arial Bold.ttf', '/System/Library/Fonts/Helvetica.ttc',
                '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf']


def yer_tutucu(v, T, s):
    """eksik sahnenin yerine koyu kart: tür, ad, haritadaki tarif ve süre (PNG; bölüm çizilirken tekrar eder)."""
    p = is_(v, f"yer_{T['cz']}", f"{s['id']}.png"); W, H = T['W'], T['H']; fps = T['FN'] / T['FD']
    metin = [('YER TUTUCU · ' + s['tip'].upper(), 0.028), (s['id'], 0.06), (s.get('ne') or '', 0.03),
             (f"{fmt(s['f0'] / fps)} – {fmt(s['f1'] / fps)} · {(s['f1'] - s['f0']) / fps:.1f} sn", 0.028)]
    pm = kucuk_parmak(metin, W, H)
    if os.path.exists(p) and joku(p + '.json', {}).get('parmak') == pm: return p
    try:
        from PIL import Image, ImageDraw, ImageFont
        im = Image.new('RGB', (W, H), (18, 20, 25)); d = ImageDraw.Draw(im)
        yt = next((f for f in YAZI_TIPLERI if os.path.exists(f)), None)
        y = int(H * 0.30)
        for i, (t, boy) in enumerate(metin):
            if not t: continue
            fnt = ImageFont.truetype(yt, int(H * boy)) if yt else ImageFont.load_default()
            satirlar = [t] if i != 2 else _sar(t, 60)
            for st in satirlar:
                w_ = d.textlength(st, font=fnt)
                d.text(((W - w_) / 2, y), st, font=fnt, fill=(235, 235, 235) if i == 1 else (150, 156, 168))
                y += int(H * boy * 1.45)
            y += int(H * 0.02)
        d.rectangle([int(W * 0.08), int(H * 0.08), int(W * 0.92), int(H * 0.92)], outline=(70, 76, 90), width=max(2, H // 360))
        im.save(p + '.yazilir.png'); os.replace(p + '.yazilir.png', p)
    except ImportError:
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'lavfi', '-i', f'color=c=0x121419:s={W}x{H}', '-frames:v', '1', p], check=True)
    jyaz(p + '.json', dict(parmak=pm)); return p


def _sar(t, en):
    out, s = [], ''
    for k in t.split():
        if len(s) + len(k) + 1 > en and s: out.append(s); s = k
        else: s = (s + ' ' + k).strip()
    return out + ([s] if s else [])


# ------------------------------------------------------------------ bölümler
def bolum_tarifi(v, T, g0, g1):
    """[g0, g1) bölümünün girdileri ve süzgeci; parmak değişmediyse bölüm yeniden çizilmez."""
    fps = T['FN'] / T['FD']; fps_s = f"{T['FN']}/{T['FD']}"; W, H = T['W'], T['H']
    giris, fl, iz = [], [], []
    # 4K'da art arda gelen çizilmiş parçalar tek girdi olur (concat demuxer, tek çözücü). Her parça ayrı girdi olunca 4K çözücülerin
    # belleği toplanıyor; 4 GB'lık sanal makinede 60 saniyelik bölüm (11 parça) bellekten düşüyordu (27 Kas, 7 beceri). Kare zamanı
    # kare sırasından yeniden yazılır; kare sayısını bolum_ciz denetler. 1080p'de yol ve parmak değişmedi.
    tek_girdi = T['cz'] == '4K'; grup = []
    def grubu_kapat():
        if not grup: return
        i = len(giris); liste = is_(v, f"bolum_{T['cz']}", f'l_{g0:06d}_{g1:06d}_{i:02d}.txt')
        with open(liste, 'w', encoding='utf-8') as f: f.write(''.join("file '" + x.replace("'", "'\\''") + "'\n" for x in grup))
        giris.append(['-f', 'concat', '-safe', '0', '-i', liste])
        fl.append(f"[{i}:v]setpts=N*{T['FD']}/{T['FN']}/TB,format=yuv420p,setsar=1[v{i}]"); grup.clear()
    for tur, s, a, b in parcalar(T, g0, g1):
        if not (tek_girdi and tur in CIZILEN): grubu_kapat()
        i = len(giris); n = b - a
        if tur in CIZILEN:
            ad = berk_parca_adi(T, s, a, b); yol = is_(v, f"parca_{T['cz']}", ad + '.mp4'); iz.append([tur, berk_parca_parmak(T, s, a, b)])
            if tek_girdi: grup.append(yol); continue
            giris.append(['-i', yol])
            fl.append(f"[{i}:v]trim=end_frame={n},setpts=PTS-STARTPTS,format=yuv420p,setsar=1[v{i}]")
        elif tur == 'yer':
            png = yer_tutucu(v, T, s)
            giris.append(['-loop', '1', '-framerate', fps_s, '-i', png]); iz.append(['yer', parmak(png), n])
            fl.append(f"[{i}:v]trim=end_frame={n},setpts=PTS-STARTPTS,scale=out_color_matrix=bt709:out_range=tv,format=yuv420p,setsar=1[v{i}]")
        else:
            j = a - s['f0']; z = [f'setpts=PTS-STARTPTS', f'fps={fps_s}']
            if s.get('olcekle'): z.append(f'scale={W}:{H}:flags=lanczos')
            if s.get('aralik'): z.append('scale=in_range=pc:out_range=tv')
            if s.get('rgb'): z.append('scale=out_color_matrix=bt709:out_range=tv')
            z += [f'trim=start_frame={j}:end_frame={j + n}', 'setpts=PTS-STARTPTS', 'format=yuv420p', 'setsar=1']
            if s.get('suzgec'): z.append(s['suzgec'])
            if s.get('uzat') and b == s['f1']: z.append(f"tpad=stop_mode=clone:stop={s['uzat']}")
            if s.get('uzat') and b == s['f1']: z.append(f'trim=end_frame={n}')
            giris.append(['-i', s['dosya']]); iz.append(['klip', s['parmak'], j, n, s.get('suzgec'), s.get('uzat')])
            fl.append(f"[{i}:v]{','.join(z)}[v{i}]")
    grubu_kapat()
    nv = len(giris)
    fl.append(''.join(f'[v{i}]' for i in range(nv)) + f'concat=n={nv}:v=1:a=0[c0]'); son = 'c0'
    for u in T['ust']:
        a, b = max(u['f0'], g0), min(u['f1'], g1)
        if a >= b: continue
        i = len(giris); j = a - u['f0']
        giris.append((['-c:v', 'libvpx-vp9'] if u['vp9'] else []) + ['-i', u['dosya']]); iz.append(['ust', u['parmak'], j, a - g0, b - a, u['x'], u['y']])
        # Katmanın yeri kare sayısıyla verilir ve yarım kare öne alınır; sonuna bir kopya kare eklenir (27 Kas, 7 beceri; deneme:
        # motor/birlestirme/hiza_dene.py). Neden: bindirme, katmanın o ana kadar gelmiş son karesini gösterir ve katman bitince hemen
        # bırakır. Eski süzgeç (PTS + başlangıç/kare hızı) 29,97'de katmanı videonun karesinden bir milisaniyenin kesri kadar önce ya da
        # sonra düşürüyordu: webm zamanı milisaniyeye, concat mikrosaniyeye yuvarlar, setpts kesirli sonucu aşağı keser. Sonra düşünce
        # katman yer yer bir kare geç (bir kare yinelenip biri atlanarak) görünüyor, önce düşünce son karesi hiç görünmüyordu. Yarım
        # kare pay bu yuvarlamaların hepsinden büyük; kopya kare son kareyi kendi süresince ekranda tutar. 25 karede sonuç aynıdır.
        oz = f'setpts=PTS-STARTPTS,fps={fps_s},' if u.get('fps') else ''         # başka kare hızındaki katman önce bu hıza
        fl.append(f"[{i}:v]{oz}trim=start_frame={j}:end_frame={j + b - a},tpad=stop_mode=clone:stop=1,settb=AVTB,"
                  f"setpts=(N+{a - g0}-0.5+0.5*not(N+{a - g0}))*{T['FD']}/{T['FN']}/TB[u{i}]")
        fl.append(f"[{son}][u{i}]overlay={u['x']}:{u['y']}:eof_action=pass:format=auto[o{i}]"); son = f'o{i}'
    c = T['kod']; G = int(round(2 * fps))
    kod = ['-c:v', 'libx264', '-preset', 'medium', '-crf', str(c['crf']), '-maxrate', c['maxrate'], '-bufsize', c['bufsize'],
           '-x264-params', 'aq-mode=3', '-bf', '0', '-g', str(G), '-r', fps_s, '-pix_fmt', 'yuv420p', '-color_range', 'tv',
           '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-an']
    pm = kucuk_parmak(dict(surum=SURUM, g=[g0, g1], iz=iz, fl=fl, kod=kod))
    return giris, fl, son, kod, pm


DILIM_SN = 90          # 4K bölüm (ya da ekleme) kodlamasının tahmini bundan uzunsa dilimlerle kodlanır (5 Ara 2026)


def dilimli_kodla(v, T, giris, fl, son, kod, pm, p, n, butce, log, cizilen, ad):
    """uzun kodlamayı dilimlere böler: her dilim aynı süzgeç çizgesiyle, çıkışta trim ile ayrı dosyaya kodlanır (her biri ayrı çağrıya
    sığar; yarıda kalırsa kaldığı dilimden sürer), sonra akış kopyasıyla p'de birleşir. Dilim boyu ilk seferde seçilir, p + '.dilim.json'da
    saklanır. giris: düz ffmpeg girdi listesi; fl: süzgeç çizgesi, son: çıkış etiketi. Dönüş: (hazır mı, çizilen sayısı)."""
    hz = hiz(v, f"bolum_{T['cz']}", 6.0)
    dj = p + '.dilim.json'; d = joku(dj, {}) or {}
    if d.get('parmak') != pm: d = dict(parmak=pm, S=max(150, int(hz * 60)), bitti=[])
    S = d['S']; dilimler = [(x, min(x + S, n)) for x in range(0, n, S)]
    for i, (x0, x1) in enumerate(dilimler):
        q = f'{p}.d{i:02d}.mp4'
        if i in d['bitti'] and os.path.exists(q): continue
        t_ = (x1 - x0) / hz + x0 / (4 * hz) + 8                        # kodlama + dilimden önceki karelerin çözülmesi
        if not butce.yeter(t_ + 5) and (cizilen or not butce.yeter(0.5 * t_)): jyaz(dj, d); return False, cizilen
        t0 = time.time(); gec = q + '.yazilir.mp4'
        cmd = (['ffmpeg', '-v', 'error', '-y'] + giris + ['-filter_complex', ';'.join(fl + [f'[{son}]trim=start_frame={x0}:end_frame={x1},setpts=PTS-STARTPTS[dl]']),
               '-map', '[dl]'] + kod + [gec])
        rr = subprocess.run(cmd, capture_output=True, text=True)
        if rr.returncode != 0: raise RuntimeError(f'{ad} dilim {i + 1}: ffmpeg ({rr.returncode}): {rr.stderr.strip()[-600:]}')
        k = berk.kare_say(gec)
        if k != x1 - x0: raise RuntimeError(f'{ad} dilim {i + 1}: {k} kare çıktı, {x1 - x0} bekleniyordu')
        os.replace(gec, q); sure = time.time() - t0; d['bitti'].append(i); jyaz(dj, d); cizilen += 1
        hiz_yaz(v, f"bolum_{T['cz']}", (x1 - x0) / max(sure, 0.1)); log(f'  {ad} dilim {i + 1}/{len(dilimler)}: {x1 - x0} kare, {sure:.0f} sn')
    liste = p + '.dilim.txt'
    with open(liste, 'w', encoding='utf-8') as f:
        f.write(''.join("file '" + f'{p}.d{i:02d}.mp4'.replace("'", "'\\''") + "'\n" for i in range(len(dilimler))))
    gec = p + '.yazilir.mp4'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', liste, '-c', 'copy', gec], check=True)
    k = berk.kare_say(gec)
    if k != n: raise RuntimeError(f'{ad}: dilimlerden {k} kare çıktı, {n} bekleniyordu')
    os.replace(gec, p); jyaz(p + '.json', dict(parmak=pm, kare=n, dilim=len(dilimler), tarih=simdi()))
    log(f'  {ad}: {len(dilimler)} dilim birleşti, {n} kare')
    return True, cizilen


def bolum_ciz(v, T, k0, k1, butce, log):
    """[k0, k1) aralığının bölümleri. Dönüş: (hepsi hazır mı, [(dosya, kare)], çizilen sayısı)."""
    out, cizilen = [], 0
    g0 = (k0 // T['B']) * T['B']
    while g0 < k1:
        a, b = max(g0, k0), min(g0 + T['B'], k1)
        giris, fl, son, kod, pm = bolum_tarifi(v, T, a, b)
        p = is_(v, f"bolum_{T['cz']}", f'b_{a:06d}_{b:06d}.mp4'); r = joku(p + '.json')
        if not (r and r.get('parmak') == pm and os.path.exists(p)):
            tahmin = (b - a) / hiz(v, f"bolum_{T['cz']}", 30.0 if T['cz'] == '1080p' else 6.0) + 5
            if T['cz'] == '4K' and tahmin > DILIM_SN:                 # yavaş ya da yüklü makine: dilimlerle (5 Ara 2026)
                hazir, cizilen = dilimli_kodla(v, T, [x for g in giris for x in g], fl, son, kod, pm, p, b - a, butce, log, cizilen, f'bölüm {a}–{b}')
                if not hazir: return False, out, cizilen
                out.append((p, b - a, pm)); g0 += T['B']; continue
            if not butce.yeter(tahmin + 5) and (cizilen or not butce.yeter(0.5 * tahmin)): return False, out, cizilen
            t0 = time.time(); gec = p + '.yazilir.mp4'
            cmd = ['ffmpeg', '-v', 'error', '-y'] + [x for g in giris for x in g] + ['-filter_complex', ';'.join(fl), '-map', f'[{son}]'] + kod + [gec]
            rr = subprocess.run(cmd, capture_output=True, text=True)
            if rr.returncode != 0: raise RuntimeError(f'bölüm {a}–{b}: ffmpeg: {rr.stderr.strip()[-600:]}')
            n = berk.kare_say(gec)
            if n != b - a: raise RuntimeError(f'bölüm {a}–{b}: {n} kare çıktı, {b - a} bekleniyordu')
            os.replace(gec, p); sure = time.time() - t0
            jyaz(p + '.json', dict(parmak=pm, kare=n, sure=round(sure, 1), tarih=simdi())); cizilen += 1
            hiz_yaz(v, f"bolum_{T['cz']}", n / max(sure, 0.1)); log(f"  bölüm {a}–{b}: {n} kare, {sure:.0f} sn")
        out.append((p, b - a, pm)); g0 += T['B']
    return True, out, cizilen


def ekleme_ciz(v, T, e, c0, c1, butce, log):
    """eklemenin [c0, c1) kareleri, bölüm ızgarasında (B kare) ve bölümlerle aynı kodlamayla (akış kopyasıyla art arda konur).
    Slayt eklemesi motorun tam ekran slaydıyla çizilir (planın slaydıyla aynı görünüm); gecis varsa slayt o geçişle girer.
    Dönüş: (hepsi hazır mı, [(dosya, kare, parmak)], çizilen sayısı)."""
    fps_s = f"{T['FN']}/{T['FD']}"; W, H = T['W'], T['H']; c = T['kod']; G = int(round(2 * T['FN'] / T['FD']))
    kod = ['-c:v', 'libx264', '-preset', 'medium', '-crf', str(c['crf']), '-maxrate', c['maxrate'], '-bufsize', c['bufsize'],
           '-x264-params', 'aq-mode=3', '-bf', '0', '-g', str(G), '-r', fps_s, '-pix_fmt', 'yuv420p', '-color_range', 'tv',
           '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-an']
    out, cizilen = [], 0
    g = (c0 // T['B']) * T['B']
    while g < c1:
        a, b = max(g, c0), min(g + T['B'], c1); n = b - a; g += T['B']
        if e.get('slayt'):
            z = [f'trim=end_frame={n}', 'setpts=PTS-STARTPTS', 'format=yuv420p', 'setsar=1']
        else:
            z = ['setpts=PTS-STARTPTS', f'fps={fps_s}']
            if e.get('olcekle'): z.append(f'scale={W}:{H}:flags=lanczos')
            if e.get('aralik'): z.append('scale=in_range=pc:out_range=tv')
            if e.get('rgb'): z.append('scale=out_color_matrix=bt709:out_range=tv')
            z += [f'trim=start_frame={a}:end_frame={b}', 'setpts=PTS-STARTPTS', 'format=yuv420p', 'setsar=1']
            if e.get('uzat') and b == e['n']: z += [f"tpad=stop_mode=clone:stop={e['uzat']}", f'trim=end_frame={n}']
        pm = kucuk_parmak(dict(surum=SURUM, ekleme=e['id'], kaynak=e.get('parmak'), gecis=e.get('gecis'), c=[a, b], W=W, H=H, z=z,
                               kod=kod, ara=c['ara_crf'] if e.get('slayt') else None))
        p = is_(v, f"bolum_{T['cz']}", f"e_{e['id']}_{a:06d}_{b:06d}.mp4"); r = joku(p + '.json')
        if not (r and r.get('parmak') == pm and os.path.exists(p)):
            hz = hiz(v, f"bolum_{T['cz']}", 30.0 if T['cz'] == '1080p' else 6.0)
            dilimli = T['cz'] == '4K' and n / hz + 5 > DILIM_SN
            ara = is_(v, f"parca_{T['cz']}", f"e_{e['id']}_{a:06d}_{b:06d}.mp4")
            apm = kucuk_parmak(dict(surum=SURUM, ekleme=e['id'], kaynak=e.get('parmak'), gecis=e.get('gecis'), c=[a, b], W=W, H=H, crf=c['ara_crf']))
            ara_hazir = bool(e.get('slayt')) and os.path.exists(ara) and (joku(ara + '.json', {}) or {}).get('parmak') == apm
            tahmin = (n / hiz(v, f"slayt_{T['cz']}", 15.0) + 5 if e.get('slayt') and not ara_hazir else 0) + (0 if dilimli else n / hz + 10)
            if tahmin and not butce.yeter(tahmin + 5) and (cizilen or not butce.yeter(0.5 * tahmin)): return False, out, cizilen
            t0 = time.time()
            if e.get('slayt'):
                if not ara_hazir:
                    import duzen
                    S = [dict(f=0, dosya=e['slayt'], parmak=e['parmak'])]
                    if e.get('gecis'): S = [dict(f=-10 ** 6, dosya=e['slayt'], parmak=e['parmak'])] + [dict(S[0], tur=e['gecis'])]
                    D = duzen.Duzen(S, W, H, T['FN'] / T['FD'], oran=T['split_oran'])
                    yazilan, _ = berk.ciz_slayt(a, b, D, W, H, T['FN'], T['FD'], ara, crf=c['ara_crf'])
                    if yazilan != n: raise RuntimeError(f"ekleme {e['id']} {a}–{b}: {yazilan}/{n} kare çizilebildi")
                    jyaz(ara + '.json', dict(parmak=apm, kare=n, tarih=simdi()))
                giris = ara
            else:
                giris = e['dosya']
            if dilimli:
                hazir, cizilen = dilimli_kodla(v, T, ['-i', giris], [f"[0:v]{','.join(z)}[e0]"], 'e0', kod, pm, p, n, butce, log, cizilen,
                                               f"ekleme {e['id']} {a}–{b}")
                if not hazir: return False, out, cizilen
                out.append((p, n, pm)); continue
            gec = p + '.yazilir.mp4'
            rr = subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', giris, '-vf', ','.join(z)] + kod + [gec], capture_output=True, text=True)
            if rr.returncode != 0: raise RuntimeError(f"ekleme {e['id']} {a}–{b}: ffmpeg: {rr.stderr.strip()[-600:]}")
            k = berk.kare_say(gec)
            if k != n: raise RuntimeError(f"ekleme {e['id']} {a}–{b}: {k} kare çıktı, {n} bekleniyordu")
            os.replace(gec, p); sure = time.time() - t0; cizilen += 1
            jyaz(p + '.json', dict(parmak=pm, kare=n, sure=round(sure, 1), tarih=simdi()))
            log(f"  ekleme {e['id']} {a}–{b}: {n} kare, {sure:.0f} sn")
        out.append((p, n, pm))
    return True, out, cizilen


def calis_zaman(v, tur, T, kesit, butce, log, hizli):
    """zaman çizgili video (5 Ara 2026): çıkışın [k0, k1) aralığı kaynak parçalarına ve eklemelere bölünür. Kaynak parçaları planın
    karelerinde çizilir (parça ve bölüm önbelleği öbür çizimlerle ortak), eklemeler araya girer; ses ayardaki karışımdan, çıkışın
    zamanında. Dönüş calis gibi."""
    cz = T['cz']; fps = T['FN'] / T['FD']; N = T['N']
    if tur in ('onizleme', '4K_kesit'):
        if kesit: k0, k1 = int(round(kesit[0] * fps)), int(round(kesit[1] * fps))
        elif T['onizleme']: k0, k1 = int(round(T['onizleme'][0] * fps)), int(round(T['onizleme'][1] * fps))
        else: k0, k1 = 0, min(N, 2 * T['B'])
        k0, k1 = max(0, k0), min(N, k1)
    else: k0, k1 = 0, N
    if k0 >= k1: return 'hata', f'boş aralık: {k0}–{k1}'
    if hizli: return 'hata', 'zaman çizgili videoda hızlı birleştirme yok'
    if not iz_aralik(v, T, k0, k1, butce, log): return 'bekliyor', 'yüz izi sürüyor (yeniden çağır)'
    denetim_yaz(v, T)
    tp = tarif_parmak(T, k0, k1)
    son = next((x for x in reversed(kayit(v)['surumler']) if x['tur'] == tur and x.get('tarif') == tp and os.path.exists(x['dosya'])), None)
    if son: return 'tamam', f"değişiklik yok, son {tur}: {os.path.basename(son['dosya'])}"
    pz = zaman_parcalari(T, k0, k1); bolumler, nb, ng = [], 0, 0
    for t_, z, a, b in pz:                                         # önce bütün çizilen parçalar (calis gibi), sonra bölümler
        if t_ != 'kaynak': continue
        hazir, n_ = berk_ciz(v, T, parcalar(T, a, b), butce, log); nb += n_
        if not hazir: return 'bekliyor', f'parçalar sürüyor ({nb} parça çizildi; yeniden çağır)'
    for t_, z, a, b in pz:
        if t_ == 'kaynak': hazir, bl, n_ = bolum_ciz(v, T, a, b, butce, log)
        else: hazir, bl, n_ = ekleme_ciz(v, T, z, a, b, butce, log)
        ng += n_; bolumler += bl
        if not hazir: return 'bekliyor', f'bölümler sürüyor ({ng} bölüm çizildi; yeniden çağır)'
    olcum = T['ses_kazanc_db'] is None and (joku(is_(v, 'ses_olcum.json'), {}) or {}).get('parmak') != T['ses_parmak']
    if not butce.yeter(15 + (k1 - k0) / fps * 0.05 + (40 if olcum else 0)): return 'bekliyor', 'ses ve son birleştirme bir sonraki çağrıda'
    m4a, kazanc = ses_kur(v, T, k0, k1)
    cikti, no = cikti_adi(v, tur, T, k0, k1)
    birlestir_son(v, T, bolumler, m4a, cikti)
    d = dogrula(v, T, cikti, k1 - k0)
    if not d['tamam']: raise RuntimeError(f'{os.path.basename(cikti)} doğrulanamadı: {d}')
    kd = kayit(v)
    kd['surumler'].append(dict(tur=tur, no=no, dosya=cikti, tarih=simdi(), kesit=[k0, k1], cz=cz, tarif=tp, bolumler=[b_[2] for b_ in bolumler],
                               yer_tutucu=T['yer'], hizli=False, zaman=[[t_, z['id'] if t_ == 'ekleme' else None, a, b] for t_, z, a, b in pz],
                               ses=dict(kazanc_db=kazanc, lufs=d['lufs'], tepe_dbtp=d['tepe_dbtp']), dogrulama=d))
    jyaz(is_(v, 'kayit.json'), kd)
    if tur in ('video', '4K'):
        dj = os.path.join(v.klasor, 'durum.json'); dd = joku(dj, {}) or {}
        if tur == 'video': dd['surum'] = f'v{no}'
        dd['surum_dosyasi'] = os.path.relpath(cikti, v.klasor); dd['cozunurluk'] = cz; jyaz(dj, dd)
    v.gunluk(f"birleştirme {tur} (zaman çizgisi): {os.path.basename(cikti)} ({d['kare']} kare, {d['boyut_mb']} MB, {d['lufs']} LUFS)")
    return 'tamam', (f"{os.path.basename(cikti)}: {fmt(k0 / fps)}–{fmt(k1 / fps)} (çıkışın zamanı), {d['kare']} kare, {d['boyut_mb']} MB, "
                     f"ses {d['lufs']} LUFS (kazanç {kazanc:+.1f} dB, tepe {d['tepe_dbtp']} dBTP); parçalar: "
                     + ', '.join(f"plan {a}–{b}" if t_ == 'kaynak' else f"{z['id']} {a}–{b}" for t_, z, a, b in pz) + f"; uyarı {len(T['uyari'])}")


# ------------------------------------------------------------------ ses
SINIR_GECIKME = 239  # alimiter attack=5 ms, 48 kHz: ölçülen gecikme (örnek); attack 3 ms → 143

def ses_olc(v, T):
    """sesin bütünleşik düzeyi ve gerçek tepesi (kazanç hesabı için; dosya değişmedikçe yeniden ölçülmez)."""
    j = is_(v, 'ses_olcum.json'); r = joku(j, {}) or {}
    if r.get('parmak') == T['ses_parmak']: return r
    e = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', T['ses'], '-af', 'loudnorm=I=-14:TP=-1:print_format=json', '-f', 'null', '-'],
                       capture_output=True, text=True).stderr
    m = json.loads(e[e.rindex('{'):e.rindex('}') + 1])
    r = dict(parmak=T['ses_parmak'], I=float(m['input_i']), TP=float(m['input_tp']), tarih=simdi()); jyaz(j, r); return r


def ses_kur(v, T, k0, k1):
    """[k0, k1) aralığının sesi: kazanç (hedef −14 LUFS), sınırlayıcı, 20 ms giriş ve 40 ms çıkış yumuşatması, AAC 192k, iki kanal.
    AAC'de yoğunluk stereosu ve gürültü yerleştirme kapalı: tek kanallı konuşmanın üstünde stereo müzik varken parlak seslerde
    gerçek tepeyi 2,4 dB taşırıyordu (15 dakika demo görüşmesi, 5 Ara 2026)."""
    fps = T['FN'] / T['FD']; t0, t1 = k0 / fps, k1 / fps
    kazanc = T['ses_kazanc_db']
    if kazanc is None: kazanc = round(max(-10.0, min(15.0, T['ses_hedef'] - ses_olc(v, T)['I'])), 1)
    # yalnız aralık okunur (ses bir videonun içindeyse dosyanın tamamı okunmasın); örnek hassasiyeti atrim'de
    oku = ['-ss', f'{t0:.6f}', '-t', f'{t1 - t0 + 0.5:.6f}'] if t0 > 0 else ['-t', f'{t1 + 0.5:.6f}']
    # alimiter ileriye bakışı (attack 5 ms) çıkışı SINIR_GECIKME örnek geciktirir; bu ffmpeg'de latency seçeneği yok. Aralık o kadar
    # uzun okunur, sınırlayıcıdan sonra baştan o kadar örnek atılır: ses kaynakla örnek düzeyinde hizalı kalır (4 Ara 2026; ölçüm 239 → 0).
    D = SINIR_GECIKME
    sz = (f"asetpts=PTS-STARTPTS,atrim=end={t1 - t0 + D / 48000:.6f},aresample=48000,volume={kazanc}dB,"
          f"alimiter=limit={T['ses_sinir']}:attack=5:level=false,atrim=start_sample={D},asetpts=N/SR/TB,"
          f"afade=t=in:d=0.02,afade=t=out:st={max(0.0, t1 - t0 - 0.04):.6f}:d=0.04")
    pm = kucuk_parmak(dict(s=T['ses_parmak'], sz=sz, oku=oku, kod='aac_is0_pns0'))
    p = is_(v, 'ses', f'ses_{k0:06d}_{k1:06d}.m4a'); r = joku(p + '.json')
    if r and r.get('parmak') == pm and os.path.exists(p): return p, kazanc
    subprocess.run(['ffmpeg', '-v', 'error', '-y'] + oku + ['-i', T['ses'], '-map', '0:a:0', '-af', sz, '-ac', '2', '-c:a', 'aac', '-b:a', '192k', '-aac_is', '0', '-aac_pns', '0',
                    '-ar', '48000', p + '.yazilir.m4a'], check=True)
    os.replace(p + '.yazilir.m4a', p); jyaz(p + '.json', dict(parmak=pm, kazanc_db=kazanc)); return p, kazanc


# ------------------------------------------------------------------ sürüm
def cikti_adi(v, tur, T, k0, k1):
    fps = T['FN'] / T['FD']; d = os.path.join(v.klasor, 'surumler'); os.makedirs(d, exist_ok=True)
    # kayıttaki adlar da dolu sayılır: klasörden kaldırılmış (kenara alınmış) bir sürümün adı ve numarası yeniden kullanılmaz
    eski_adlar = {os.path.basename(x['dosya']) for x in kayit(v)['surumler'] if x.get('dosya')}
    if tur in ('onizleme', '4K_kesit'):
        dk = k1 / fps / 60; mmss = lambda f: f'{int(f / fps // 60):02d}{int(f / fps % 60):02d}'
        if k0 == 0 and k1 == T['N']: konu = 'tam'
        elif k0 == 0: konu = f'ilk{round(dk)}dk' if abs(dk - round(dk)) < 0.02 and round(dk) > 0 else f'ilk{int(round(k1 / fps))}sn'
        else: konu = f'{mmss(k0)}_{mmss(k1)}'
        taban = f"onizleme_{'4K_' if tur == '4K_kesit' else ''}{konu}_{bugun()}"
        for ek in [''] + [f'_{c}' for c in 'bcdefghijklmnopqrstuvwxyz']:
            if not os.path.exists(os.path.join(d, taban + ek + '.mp4')) and taban + ek + '.mp4' not in eski_adlar: return os.path.join(d, taban + ek + '.mp4'), None
    ad = video_adi(v)
    if tur == '4K':
        no = next((x['no'] for x in reversed(kayit(v)['surumler']) if x['tur'] == 'video' and x.get('no')), None)
        if no is None: raise RuntimeError("4K için önce 1080p sürüm çizilmeli")
    else:
        nolar = [int(m.group(1)) for f in set(os.listdir(d)) | eski_adlar for m in [re.match(re.escape(ad) + r'_.*_v(\d+)_(1080p|4K)\.mp4$', f)] if m]
        no = max(nolar, default=0) + 1
    p = os.path.join(d, f"{ad}_{bugun()}_v{no}_{'4K' if tur == '4K' else '1080p'}.mp4")
    if os.path.exists(p): raise RuntimeError(f'{os.path.basename(p)} zaten var (eski sürümün üstüne yazılmaz)')
    return p, no


def birlestir_son(v, T, bolumler, m4a, cikti):
    """bölümler akış kopyasıyla art arda, ses eklenir; dosyanın başına dizin (faststart). Listeye her bölümün kesin süresi yazılır
    (kare × FD/FN sn, birikimli yuvarlama): süre yazılmazsa concat onu dosyanın başlığından alır; başlıktaki süre ms'ye yukarı yuvarlı
    olduğu için her sınırda 1 ms'ye kadar gecikme birikir ve görüntü sesin gerisine düşer (hızlı birleştirmede 189 parçada 72 ms
    ölçüldü, 27 Kas 2026; 60 sn'lik bölümlerde 19 dakikada en çok 19 ms)."""
    liste = is_(v, f"liste_{T['cz']}.txt"); sat = []; kare = us0 = 0
    for p, n, _ in bolumler:
        kare += n; us = round(kare * T['FD'] * 1000000 / T['FN'])
        sat.append("file '" + p.replace("'", "'\\''") + f"'\nduration {(us - us0) / 1e6:.6f}\n"); us0 = us
    open(liste, 'w').write(''.join(sat))
    gec = cikti[:-4] + '.yazilir.mp4'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', liste, '-i', m4a, '-map', '0:v', '-map', '1:a',
                    '-c', 'copy', '-movflags', '+faststart', gec], check=True)
    os.replace(gec, cikti)


def dogrula(v, T, cikti, n_beklenen):
    """kare sayısı, süreler, ses düzeyi (LUFS) ve gerçek tepe."""
    r = json.loads(subprocess.check_output(['ffprobe', '-v', 'error', '-count_packets', '-show_entries',
                   'stream=codec_type,width,height,nb_read_packets,duration', '-of', 'json', cikti]))
    vs = next(s for s in r['streams'] if s['codec_type'] == 'video'); au = next((s for s in r['streams'] if s['codec_type'] == 'audio'), None)
    e = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', cikti, '-map', '0:a', '-af', 'ebur128=peak=true', '-f', 'null', '-'],
                       capture_output=True, text=True).stderr
    I = re.findall(r'I:\s+(-?[\d.]+) LUFS', e); TP = re.findall(r'Peak:\s+(-?[\d.]+) dBFS', e)
    d = dict(kare=int(vs['nb_read_packets']), beklenen=n_beklenen, video_sn=round(float(vs['duration']), 3),
             ses_sn=round(float(au['duration']), 3) if au else None, lufs=float(I[-1]) if I else None, tepe_dbtp=float(TP[-1]) if TP else None,
             boyut_mb=round(os.path.getsize(cikti) / 1e6, 1))
    d['tamam'] = d['kare'] == n_beklenen and au is not None and abs(d['ses_sn'] - d['video_sn']) < 0.1
    return d


def calis(v, tur, kesit=None, yer_tutucu=False, butce=None, log=print, hizli=False):
    """tur: onizleme | video | 4K. Dönüş: ('tamam'|'bekliyor'|'hata', mesaj)."""
    butce = butce or Butce()
    if tur == '4K' and kesit: tur = '4K_kesit'                     # 4K deneme kesiti: süre ve görüntü 1080p ile karşılaştırılır
    cz = '4K' if tur.startswith('4K') else '1080p'
    if cz == '4K': yer_tutucu = False
    T = tarif(v, cz, yer_tutucu); denetim_yaz(v, T)
    if T['hata']: return 'bekliyor', f"çizilemiyor: {T['hata'][0]}" + (f' (+{len(T["hata"]) - 1} sorun; kurgu/birlestir_denetim.txt)' if len(T['hata']) > 1 else '')
    if T.get('zaman'): return calis_zaman(v, tur, T, kesit, butce, log, hizli)
    fps = T['FN'] / T['FD']; N = T['N']
    if tur in ('onizleme', '4K_kesit'):
        if kesit: k0, k1 = int(round(kesit[0] * fps)), int(round(kesit[1] * fps))
        elif T['onizleme']: k0, k1 = int(round(T['onizleme'][0] * fps)), int(round(T['onizleme'][1] * fps))
        else: k0, k1 = 0, min(N, 2 * T['B'])
        k0, k1 = max(0, k0), min(N, k1)
    else: k0, k1 = 0, N
    if not iz_uygula(v, T, k0, k1, butce, log): return 'bekliyor', 'yüz izi sürüyor (yeniden çağır)'
    denetim_yaz(v, T)
    tp = tarif_parmak(T, k0, k1) + ('-hizli' if hizli else '')
    son = next((x for x in reversed(kayit(v)['surumler']) if x['tur'] == tur and x.get('tarif') == tp and os.path.exists(x['dosya'])), None)
    if son: return 'tamam', f"değişiklik yok, son {tur}: {os.path.basename(son['dosya'])}"
    birim = parcalar(T, k0, k1)
    hazir, nb = berk_ciz(v, T, birim, butce, log)
    if not hazir: return 'bekliyor', f'parçalar sürüyor ({nb} parça çizildi; yeniden çağır)'
    if hizli:
        # Hızlı birleştirme (yalnız önizleme): bölümler yeniden kodlanmaz, çizilmiş parçalar akış kopyasıyla art arda konur. Görüntü
        # parçaların ara kalitesindedir (son kaliteden yüksek), dosya biraz büyük olur, kare aralarında B kareleri vardır. Klip ya da
        # katman olan aralıkta kullanılamaz. Neden: 4K bölüm kodlaması yavaş makinede tek çağrıya sığmıyor (27 Kas, 7 beceri).
        if tur in ('video', '4K'): return 'hata', 'hızlı birleştirme yalnız önizlemede; son sürüm bölüm kodlamasıyla çizilir'
        if any(x[0] not in CIZILEN for x in birim) or any(max(u['f0'], k0) < min(u['f1'], k1) for u in T['ust']):
            return 'hata', 'hızlı birleştirme yalnız klipsiz ve katmansız aralıkta olur'
        bolumler = [(is_(v, f"parca_{cz}", berk_parca_adi(T, s, a, b) + '.mp4'), b - a, berk_parca_parmak(T, s, a, b)) for _, s, a, b in birim]
    else:
        hazir, bolumler, ng = bolum_ciz(v, T, k0, k1, butce, log)
        if not hazir: return 'bekliyor', f'bölümler sürüyor ({ng} bölüm çizildi; yeniden çağır)'
    olcum = T['ses_kazanc_db'] is None and (joku(is_(v, 'ses_olcum.json'), {}) or {}).get('parmak') != T['ses_parmak']
    if not butce.yeter(15 + (k1 - k0) / fps * 0.05 + (40 if olcum else 0)): return 'bekliyor', 'ses ve son birleştirme bir sonraki çağrıda'
    m4a, kazanc = ses_kur(v, T, k0, k1)
    cikti, no = cikti_adi(v, tur, T, k0, k1)
    birlestir_son(v, T, bolumler, m4a, cikti)
    d = dogrula(v, T, cikti, k1 - k0)
    if not d['tamam']: raise RuntimeError(f'{os.path.basename(cikti)} doğrulanamadı: {d}')
    kd = kayit(v)
    kd['surumler'].append(dict(tur=tur, no=no, dosya=cikti, tarih=simdi(), kesit=[k0, k1], cz=cz, tarif=tp, bolumler=[b[2] for b in bolumler],
                               yer_tutucu=T['yer'], hizli=bool(hizli), ses=dict(kazanc_db=kazanc, lufs=d['lufs'], tepe_dbtp=d['tepe_dbtp']), dogrulama=d))
    jyaz(is_(v, 'kayit.json'), kd)
    if tur in ('video', '4K'):
        dj = os.path.join(v.klasor, 'durum.json'); dd = joku(dj, {}) or {}
        if tur == 'video': dd['surum'] = f'v{no}'
        dd['surum_dosyasi'] = os.path.relpath(cikti, v.klasor); dd['cozunurluk'] = cz; jyaz(dj, dd)
    v.gunluk(f"birleştirme {tur}: {os.path.basename(cikti)} ({d['kare']} kare, {d['boyut_mb']} MB, {d['lufs']} LUFS)")
    ek = f", yer tutucu {len(T['yer'])}: {', '.join(T['yer'][:4])}" if T['yer'] else ''
    return 'tamam', (f"{os.path.basename(cikti)}: {fmt(k0 / fps)}–{fmt(k1 / fps)}, {d['kare']} kare, {d['boyut_mb']} MB, ses {d['lufs']} LUFS "
                     f"(kazanç {kazanc:+.1f} dB, tepe {d['tepe_dbtp']} dBTP){ek}; uyarı {len(T['uyari'])}" + ('; hızlı birleştirme (parçalar akış kopyası)' if hizli else ''))


# ------------------------------------------------------------------ yalnız ses değişimi
def ses_degis(v, eski_ses, butce=None, log=print):
    """Görüntüsü aynı, sesi yeni 4K sürüm (5 Ara 2026): son 4K'nın görüntüsü akış kopyasıyla, ses birlestir_ayar'daki güncel sesle;
    bir sonraki sürüm numarası, eski sürüm yerinde kalır. Yalnız görüntünün tarifi o 4K'dan beri değişmediyse: eski_ses o 4K'nın sesi
    olmalı, tarif parmağıyla denetlenir. Uzun dosyada adım adım sürer (yeniden çağır); yarım iş is klasöründe ses_degis.json'da."""
    butce = butce or Butce()
    bj = is_(v, 'ses_degis.json'); b = joku(bj, {}) or {}
    T = tarif(v, '4K')
    if T['hata']: return 'bekliyor', f"tarif kurulamıyor: {T['hata'][0]}"
    k0, k1 = 0, T['N']
    # tarif parmağı yüz izi uygulandıktan sonra hesaplanır (calis ve guncel_mi gibi)
    if not iz_aralik(v, T, k0, k1, hazirla=False): return 'bekliyor', 'yüz izi eksik; önce çizimle tamamlanmalı'
    if not b:
        s = son_surum(v, '4K')
        if not s: return 'hata', 'önce bir 4K sürüm olmalı'
        if s['kesit'] != [k0, k1]: return 'hata', f"son 4K bütün video değil: {s['kesit']}"
        es = yol_coz(eski_ses if os.path.isabs(eski_ses) else v.k(eski_ses))
        if not os.path.exists(es): return 'hata', f'eski ses yok: {eski_ses}'
        if T['ses_parmak'] == parmak(es): return 'tamam', 'ses değişmemiş; yeni sürüm gerekmiyor'
        if tarif_parmak(dict(T, ses_parmak=parmak(es)), k0, k1) != s.get('tarif'):
            return 'hata', "görüntünün tarifi son 4K'dan beri değişmiş ya da eski ses o 4K'nın sesi değil: yalnız ses değişimi yapılamaz"
        d = os.path.join(v.klasor, 'surumler'); ad = video_adi(v)
        eski_adlar = {os.path.basename(x['dosya']) for x in kayit(v)['surumler'] if x.get('dosya')}
        nolar = [int(m.group(1)) for f in set(os.listdir(d)) | eski_adlar for m in [re.match(re.escape(ad) + r'_.*_v(\d+)_(1080p|4K)\.mp4$', f)] if m]
        no = max(nolar, default=0) + 1; cikti = os.path.join(d, f"{ad}_{bugun()}_v{no}_4K.mp4")
        if os.path.exists(cikti): raise RuntimeError(f'{os.path.basename(cikti)} zaten var (eski sürümün üstüne yazılmaz)')
        b = dict(kaynak=s['dosya'], kaynak_no=s['no'], cikti=cikti, no=no, eski_ses=es, baslangic=simdi()); jyaz(bj, b)
    cikti = b['cikti']
    if not os.path.exists(cikti):
        m4a, kazanc = ses_kur(v, T, k0, k1); b.update(m4a=m4a, kazanc=kazanc); jyaz(bj, b)
        if not butce.yeter(80): return 'bekliyor', 'ses hazır; birleştirme bir sonraki çağrıda'
        gec = cikti[:-4] + '.yazilir.mp4'
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', b['kaynak'], '-i', m4a, '-map', '0:v', '-map', '1:a', '-c', 'copy',
                        '-movflags', '+faststart', gec], check=True)
        os.replace(gec, cikti); log(f'  yazıldı: {os.path.basename(cikti)}')
        if not butce.yeter(80): return 'bekliyor', 'dosya yazıldı; doğrulama bir sonraki çağrıda'
    d = dogrula(v, T, cikti, k1 - k0)
    if not d['tamam']: raise RuntimeError(f'{os.path.basename(cikti)} doğrulanamadı: {d}')
    kd = kayit(v); kay = next((x for x in kd['surumler'] if x.get('dosya') == b['kaynak']), {})
    kd['surumler'].append(dict(tur='4K', no=b['no'], dosya=cikti, tarih=simdi(), kesit=[k0, k1], cz='4K', tarif=tarif_parmak(T, k0, k1),
                               bolumler=kay.get('bolumler'), yer_tutucu=T['yer'], hizli=False,
                               ses=dict(kazanc_db=b.get('kazanc'), lufs=d['lufs'], tepe_dbtp=d['tepe_dbtp']), dogrulama=d,
                               ses_degisimi=dict(gorsel=os.path.basename(b['kaynak']), eski_ses=b['eski_ses'], yeni_ses=T['ses'])))
    jyaz(is_(v, 'kayit.json'), kd)
    dj = os.path.join(v.klasor, 'durum.json'); dd = joku(dj, {}) or {}
    dd['surum_dosyasi'] = os.path.relpath(cikti, v.klasor); dd['cozunurluk'] = '4K'; jyaz(dj, dd)
    v.gunluk(f"ses değişimi 4K: {os.path.basename(cikti)} (görüntü {os.path.basename(b['kaynak'])}, ses {os.path.relpath(T['ses'], v.klasor)}; "
             f"{d['kare']} kare, {d['lufs']} LUFS, tepe {d['tepe_dbtp']} dBTP)")
    os.replace(bj, is_(v, f"ses_degis_v{b['no']}_bitti.json"))
    return 'tamam', (f"{os.path.basename(cikti)}: {d['kare']} kare, {d['boyut_mb']} MB, ses {d['lufs']} LUFS (tepe {d['tepe_dbtp']} dBTP), "
                     f"görüntü {os.path.basename(b['kaynak'])}'tan")


# ------------------------------------------------------------------ akış için
def son_surum(v, tur):
    return next((x for x in reversed(kayit(v)['surumler']) if x['tur'] == tur and os.path.exists(x['dosya'])), None)


def guncel_mi(v, tur):
    """son sürüm bugünkü tarifle mi çizilmiş (plan, ayar, sahneler, kaynak değişmemiş)?"""
    s = son_surum(v, tur)
    if not s or s.get('yer_tutucu'): return False
    try:
        T = tarif(v, s['cz'])
        if T['hata']: return False
        k0, k1 = s['kesit'] if tur == 'onizleme' else (0, T['N'])
        if not iz_aralik(v, T, k0, k1, hazirla=False): return False
        return tarif_parmak(T, k0, k1) == s.get('tarif')
    except Exception:
        return False


def durum(v, cz='1080p'):
    T = tarif(v, cz, yer_tutucu=True); fps = T['FN'] / T['FD']
    izli = iz_aralik(v, T, 0, T['N'], hazirla=False); denetim_yaz(v, T)
    b = kaynak_parcalari(T, 0, T['N']); berkler = [x for x in b if x[0] in CIZILEN]
    hazir = sum(1 for _, s, a, c in berkler if (izli or s['tip'] == 'slayt') and
                (joku(is_(v, f"parca_{cz}", berk_parca_adi(T, s, a, c) + '.json')) or {}).get('parmak') == berk_parca_parmak(T, s, a, c))
    # (yüz izi eksikken split ve yan kadraj parmağı None döner: hazır sayılmaz)
    kay = T['nereden'] if len(T['kaynaklar']) == 1 else ', '.join(f"{ad} ({x['nereden']})" for ad, x in T['kaynaklar'].items())
    sat = [f"{v.id} · {cz} · {T['N']} kare ({fmt(T['N'] / fps)}), Berk kaynağı: {kay}",
           f"  çizilen parçalar {hazir}/{len(berkler)} hazır" + ('' if izli else ' (yüz izi eksik)') +
           f"; sahne {sum(1 for s in T['sira'] if s['tip'] not in CIZILEN)}, eksik {len(T['yer'])}"
           + (f" ({', '.join(T['yer'][:6])})" if T['yer'] else '') + f"; katman {len(T['ust'])}; zoom {len(T['zoom'])}"]
    for tur in ('onizleme', 'video', '4K'):
        s = son_surum(v, tur)
        if s: sat.append(f"  son {tur}: {os.path.basename(s['dosya'])} ({s['tarih']})")
    sat += [f'  ! {x}' for x in T['hata'][:8]] + [f'  · {x}' for x in T['uyari'][:8]]
    return '\n'.join(sat)


def main():
    ap = argparse.ArgumentParser(prog='birlestir.py'); sp = ap.add_subparsers(dest='komut')
    a = sp.add_parser('durum'); a.add_argument('video'); a.add_argument('--4k', dest='k4', action='store_true')
    for k in ('onizleme', 'video', 'dortk'):
        a = sp.add_parser(k); a.add_argument('video'); a.add_argument('--sure', type=float)
        if k != 'dortk': a.add_argument('--yer-tutucu', action='store_true')
        if k != 'video': a.add_argument('--kesit', help='A,B saniye (dortk: 4K deneme kesiti)')
        if k != 'video': a.add_argument('--hizli', action='store_true', help='bölümleri yeniden kodlamadan parçaları art arda koyar (yalnız önizleme; klipsiz, katmansız)')
    a = sp.add_parser('sesdegis', help="son 4K'nın görüntüsü + güncel ses → yeni 4K sürüm"); a.add_argument('video')
    a.add_argument('--eski-ses', required=True, help="son 4K'nın sesi (ayar dosyasındaki eski 'ses' değeri)"); a.add_argument('--sure', type=float)
    o = ap.parse_args()
    if not o.komut: ap.print_help(); return
    v = Video(o.video)
    if o.komut == 'durum': print(durum(v, '4K' if o.k4 else '1080p')); return
    if o.komut == 'sesdegis':
        try: d, m = ses_degis(v, o.eski_ses, Butce(o.sure), log=lambda s: print(s, flush=True))
        except Exception as e: d, m = 'hata', f'{type(e).__name__}: {e}'; v.gunluk(f'ses değişimi hata: {e}')
        print(f'{v.id} · sesdegis: {d} · {m}')
        if d == 'hata': sys.exit(1)
        return
    tur = {'onizleme': 'onizleme', 'video': 'video', 'dortk': '4K'}[o.komut]
    kesit = [float(x) for x in o.kesit.split(',')] if getattr(o, 'kesit', None) else None
    try:
        d, m = calis(v, tur, kesit, getattr(o, 'yer_tutucu', False), Butce(o.sure), log=lambda s: print(s, flush=True), hizli=getattr(o, 'hizli', False))
    except Exception as e:
        d, m = 'hata', f'{type(e).__name__}: {e}'; v.gunluk(f'birleştirme {tur} hata: {e}')
    print(f'{v.id} · {tur}: {d} · {m}')
    if d == 'hata': sys.exit(1)


if __name__ == '__main__':
    main()
