#!/usr/bin/env python3
# akis.py: ContentOS akışı. Uzun videonun adımlarını sırayla yürütür. Makinenin işini motorlar yapar; Claude'un ve Murathan'ın işinde
# (bakış, renk, harita, onaylar) durur, kimde beklediğini kayda ve AKIS.md'ye yazar. Motorlar kuruldukça Claude adımları makineye geçer.
#   durum [VIDEO ...]               her videonun şu anki adımı ve kimde olduğu
#   calis [VIDEO ...] [--sure SN]   makinenin sıradaki işlerini yürütür, bir sonraki bekleyen adıma kadar
#   onay VIDEO KAPI                 Murathan'ın panodaki onayını kayda yazar: kesim, harita, kare, onizleme, video, ses, son
#   isaretle VIDEO ADIM             Claude'un işini bitti diye yazar: kesim_bakisi, harita, sahneler, ses, teslim
#   renk VIDEO KAMERA=DOSYA ...     Murathan'ın renkli dosyalarını kayda yazar (ya da: renk VIDEO --gerekmez)
#   iste VIDEO onizleme|video|dortk Murathan'ın açıkça istediği makine işi, kilidi atlanarak (5 Ara 2026): akış sırası gelmeden çizer
import os, sys, argparse
KOK = os.path.dirname(os.path.abspath(__file__))                     # .../ContentOS/motor
sys.path.insert(0, KOK)
from ortak.ortak import Video, Butce, joku, jyaz, parmak, bugun, simdi, videolar_sirada, yol_coz, CONTENTOS, nfc
sys.path.insert(0, os.path.join(KOK, 'ham-kesim'))
import hamkes
sys.path.insert(0, os.path.join(KOK, 'harita'))
import harita as H
sys.path.insert(0, os.path.join(KOK, 'birlestirme'))
import birlestir as B

AKIS_DOSYASI = os.path.join(os.environ['HK_CONTENTOS'] if os.environ.get('HK_CONTENTOS') else KOK, 'AKIS.md')


def kayit(v): return joku(os.path.join(v.klasor, 'durum.json'), {}) or {}
def kayit_yaz(v, d): jyaz(os.path.join(v.klasor, 'durum.json'), d)
def akis_bilgisi(v): return kayit(v).get('akis', {})
def aralik(v): return v.k('kesim_aralik.json')


def ham_kesim_tamam(v): return all(hamkes.tamam_mi(v, a[0]) for a in hamkes.ASAMALAR)


def _isaretli(tur, ad, eser):
    """işaret ya da onay var ve bağlı olduğu dosya o günden beri değişmemiş."""
    def f(v):
        r = akis_bilgisi(v).get(tur, {}).get(ad)
        return bool(r) and (eser is None or r.get('parmak') == parmak(eser(v)))
    return f


def isaret(ad, eser=None): return _isaretli('isaretler', ad, eser)
def onay(ad, eser=None): return _isaretli('onaylar', ad, eser)


def harita_girdi_tamam(v):
    p = v.i('harita_girdi_parmak.txt')
    return os.path.exists(v.k('harita_girdi.txt')) and os.path.exists(p) and open(p).read() == parmak(v.k('dokum_kesilmis.jsonl'))


def plan_tamam(v):
    p = joku(v.k('plan.json'))
    return bool(p) and p.get('harita_parmak') == parmak(v.k('harita.json'))


def harita_dosyasi(v): return v.k('harita.json')


def renkli_bul(v):
    """kayıtta yoksa: kesilmiş dosyanın klasöründe adında kameranın etiketi ve «renkli» geçen, kesilmiş dosyadan yeni video."""
    out = {}
    d = v.cikti_klasor
    if not os.path.isdir(d): return out
    for k in v.kameralar:
        kes = v.cikti(k['etiket']); t0 = os.path.getmtime(kes) if os.path.exists(kes) else 0
        aday = [f for f in os.listdir(d) if 'renkli' in nfc(f).lower() and f" {k['etiket']} " in f" {nfc(f)} " and f.lower().endswith(('.mp4', '.mov'))]
        aday = [os.path.join(d, f) for f in aday if os.path.getmtime(os.path.join(d, f)) >= t0]
        if aday: out[k['ad']] = max(aday, key=os.path.getmtime)
    return out


def renk_hazir(v):
    a = akis_bilgisi(v)
    if a.get('renk_gerekmez'): return True
    if not a.get('renkli'):
        r = renkli_bul(v)
        return bool(r) and all(k['ad'] in r for k in v.kameralar)
    r = a.get('renkli') or {}
    if a.get('renkli_parmak') != parmak(aralik(v)): return False      # kesim değiştiyse renkli dosyalar eski kesimin
    return bool(r) and all(k['ad'] in r and os.path.exists(yol_coz(r[k['ad']])) for k in v.kameralar)


def onizleme_dosyasi(v): s = B.son_surum(v, 'onizleme'); return s['dosya'] if s else None
def video_dosyasi(v): s = B.son_surum(v, 'video'); return s['dosya'] if s else None
def onizleme_hazir(v): return B.guncel_mi(v, 'onizleme')
def video_hazir(v): return B.guncel_mi(v, 'video')


# (ad, kimde, iş, tamam mı, bağlı dosya). Kimde: makine / Claude / Murathan.
ADIMLAR = [
    ('ham_kesim', 'makine', 'ham kesim (ses, eşleme, döküm, karar, aralık, denetim, çizim, kare denetimi)', ham_kesim_tamam, None),
    ('kesim_bakisi', "Claude", 'kesim denetimine bakış (kurgu/kesim_denetim.txt), gerekirse kesim_ayar.json', isaret('kesim_bakisi', aralik), aralik),
    ('kesim_onay', 'Murathan', 'kesilmiş videolara bakış ve kesim onayı', onay('kesim', aralik), aralik),
    ('harita_girdi', 'makine', 'harita girdisi (kelimeler ve cümle listesi)', harita_girdi_tamam, None),
    ('harita', "Claude", 'kurgu haritası (harita_taslak.json, sonra motor: harita kur)', isaret('harita', harita_dosyasi), harita_dosyasi),
    ('harita_onay', 'Murathan', 'harita onayı (kilit 1)', onay('harita', harita_dosyasi), harita_dosyasi),
    ('plan', 'makine', 'birleştirme planı ve sahne işleri (plan.json)', plan_tamam, None),
    ('renk', 'Murathan', 'renk: kesilmiş videoların renkli halleri', renk_hazir, None),
    ('sahneler', "Claude", 'sahneler ve duran kareler', isaret('sahneler'), None),
    ('kare_onay', 'Murathan', 'duran kare onayı (kilit 2)', onay('kare'), None),
    ('onizleme', 'makine', 'kısa önizleme (birleştirme motoru; surumler/onizleme_…)', onizleme_hazir, None),
    ('onizleme_onay', 'Murathan', 'önizleme onayı (kilit 3)', onay('onizleme', onizleme_dosyasi), onizleme_dosyasi),
    ('video', 'makine', 'bütün video, 1080p (birleştirme motoru)', video_hazir, None),
    ('video_onay', 'Murathan', 'video onayı', onay('video', video_dosyasi), video_dosyasi),
    ('ses', "Claude", 'ses ve müzik', isaret('ses'), None),
    ('ses_onay', 'Murathan', 'ses seçimleri', onay('ses'), None),
    ('teslim', "Claude", 'denetim, 4K ve künye', isaret('teslim'), None),
    ('son_onay', 'Murathan', 'son sürüm onayı (kilit 4)', onay('son'), None),
]
AD = {a[0]: a for a in ADIMLAR}
KIMDE_EK = {'makine': 'makinede', 'Claude': "Claude'da", 'Murathan': "Murathan'da"}
ONAY_ADIM = {'kesim': 'kesim_onay', 'harita': 'harita_onay', 'kare': 'kare_onay', 'onizleme': 'onizleme_onay', 'video': 'video_onay', 'ses': 'ses_onay', 'son': 'son_onay'}
ISARET_ADIM = {'kesim_bakisi': 'kesim_bakisi', 'harita': 'harita', 'sahneler': 'sahneler', 'ses': 'ses', 'teslim': 'teslim'}
ESKI_ONAY = {'harita': 'harita', 'kare': 'stil_karesi', 'onizleme': 'onizleme', 'son': 'son_surum'}   # durum.json'daki eski onay adları


def konum(v):
    for i, (ad, kimde, is_, tamam, _) in enumerate(ADIMLAR):
        if not tamam(v): return i, ad, kimde, is_
    return len(ADIMLAR), 'bitti', '-', 'bütün adımlar tamam'


def sonraki_yaz(v):
    """kaydın sıradaki adımını akışın konumuna göre yazar («Sıra … : …», panonun okuduğu biçim)."""
    i, ad, kimde, is_ = konum(v); d = kayit(v)
    yeni = 'Bütün adımlar tamam.' if ad == 'bitti' else f"Sıra {KIMDE_EK.get(kimde, kimde)}: {is_}."
    a = d.setdefault('akis', {})
    if d.get('sonraki_adim') != yeni or a.get('adim') != ad:
        d['sonraki_adim'] = yeni; a['adim'] = ad; a['guncellendi'] = simdi(); kayit_yaz(v, d)
    return i, ad, kimde, is_


def tablo_yaz(Vs):
    s = [f'# ContentOS akışı · {simdi()}', '', '| Video | Adım | Kimde | İş |', '|---|---|---|---|']
    for v in Vs:
        i, ad, kimde, is_ = konum(v); s.append(f'| {v.id} | {i + 1}/{len(ADIMLAR)} | {kimde} | {is_} |')
    try: open(AKIS_DOSYASI, 'w').write('\n'.join(s) + '\n')
    except Exception: pass


def videolar(ids):
    Vs = []
    for x in (ids or videolar_sirada()):
        try: Vs.append(Video(x))
        except Exception as e: print(f'{x}: açılamadı ({e})')
    return Vs


def calis(ids, butce, cizim_yok=False):
    Vs = videolar(ids)
    if not Vs: print('akışta video yok (videolar/<id>/ham.json)'); tablo_yaz([]); return
    yaz = lambda x: print('  ' + x.strip(), flush=True)
    MAKINE = {'harita_girdi': H.kelimeler, 'plan': H.plan,
              'onizleme': lambda v: B.calis(v, 'onizleme', butce=butce, log=yaz), 'video': lambda v: B.calis(v, 'video', butce=butce, log=yaz)}
    for v in Vs:
        for _ in range(len(ADIMLAR)):
            i, ad, kimde, is_ = konum(v)
            if kimde != 'makine' or not butce.yeter(30): break
            if ad == 'ham_kesim':
                hamkes.calis_hepsi([v.id], butce, cizim_yok=cizim_yok)
                if not ham_kesim_tamam(v): break
            elif ad in MAKINE:
                try:
                    r = MAKINE[ad](v); d_, m_ = r if isinstance(r, tuple) else ('tamam', r)
                    print(f"{v.id} · {is_}: {m_}", flush=True)
                    if d_ != 'tamam': v.gunluk(f'{ad}: {m_}'); break           # bekliyor: eksik sahne ya da süre bitti
                except Exception as e: print(f"{v.id} · {is_}: HATA {type(e).__name__}: {e}"); v.gunluk(f'{ad} hata: {e}'); break
            else: break
        for tur in list(akis_bilgisi(v).get('elle') or []):             # Murathan'ın açıkça istediği iş (kilit atlandı)
            if tur not in ('onizleme', 'video', 'dortk') or not butce.yeter(30): continue
            try:
                d_, m_ = B.calis(v, '4K' if tur == 'dortk' else tur, butce=butce, log=yaz)
                print(f"{v.id} · istenen {tur}: {m_}", flush=True)
                if d_ == 'tamam':
                    d = kayit(v); a = d.setdefault('akis', {}); a['elle'] = [x for x in a.get('elle', []) if x != tur]
                    a.setdefault('elle_yapildi', []).append(dict(is_=tur, zaman=simdi(), ozet=str(m_)[:300])); kayit_yaz(v, d)
                else: v.gunluk(f'istenen {tur}: {m_}')
            except Exception as e: print(f"{v.id} · istenen {tur}: HATA {type(e).__name__}: {e}"); v.gunluk(f'istenen {tur} hata: {e}')
    for v in Vs:
        i, ad, kimde, is_ = sonraki_yaz(v); print(f"{v.id}: {i + 1}/{len(ADIMLAR)} · {kimde} · {is_}")
    tablo_yaz(Vs)


def durum(ids):
    Vs = videolar(ids)
    for v in Vs:
        i, ad, kimde, is_ = sonraki_yaz(v); print(f"{v.id}: {i + 1}/{len(ADIMLAR)} · {kimde} · {is_}")
    tablo_yaz(Vs)


def _yaz(v, tur, ad, adim_ad):
    eser = AD[adim_ad][4]; d = kayit(v); a = d.setdefault('akis', {}); a.setdefault(tur, {})
    a[tur][ad] = dict(tarih=bugun(), zaman=simdi(), parmak=parmak(eser(v)) if eser else None)
    if tur == 'onaylar':
        d.setdefault('onaylar', {})[ESKI_ONAY.get(ad, ad)] = bugun()
    kayit_yaz(v, d)


def main():
    ap = argparse.ArgumentParser(prog='akis.py'); sp = ap.add_subparsers(dest='komut')
    a = sp.add_parser('durum'); a.add_argument('video', nargs='*')
    a = sp.add_parser('calis'); a.add_argument('video', nargs='*'); a.add_argument('--sure', type=float); a.add_argument('--cizim-yok', action='store_true')
    a = sp.add_parser('onay'); a.add_argument('video'); a.add_argument('kapi', choices=sorted(ONAY_ADIM))
    a = sp.add_parser('isaretle'); a.add_argument('video'); a.add_argument('adim', choices=sorted(ISARET_ADIM))
    a = sp.add_parser('renk'); a.add_argument('video'); a.add_argument('dosyalar', nargs='*', help='kamera=dosya'); a.add_argument('--gerekmez', action='store_true')
    a = sp.add_parser('iste'); a.add_argument('video'); a.add_argument('is_', choices=['onizleme', 'video', 'dortk'])
    o = ap.parse_args()
    if o.komut == 'durum': durum(o.video)
    elif o.komut == 'calis': calis(o.video, Butce(o.sure), o.cizim_yok)
    elif o.komut in ('onay', 'isaretle'):
        v = Video(o.video); tur, ad, adim = ('onaylar', o.kapi, ONAY_ADIM[o.kapi]) if o.komut == 'onay' else ('isaretler', o.adim, ISARET_ADIM[o.adim])
        _yaz(v, tur, ad, adim); i, ad2, kimde, is_ = sonraki_yaz(v); print(f"{v.id}: yazıldı · şimdi {i + 1}/{len(ADIMLAR)} · {kimde} · {is_}"); tablo_yaz(videolar([]))
    elif o.komut == 'renk':
        v = Video(o.video); d = kayit(v); a = d.setdefault('akis', {})
        if o.gerekmez: a['renk_gerekmez'] = True
        else:
            r = a.setdefault('renkli', {})
            for x in o.dosyalar:
                k, p = x.split('=', 1); r[k] = p
            a['renkli_parmak'] = parmak(aralik(v))
        kayit_yaz(v, d); i, ad2, kimde, is_ = sonraki_yaz(v); print(f"{v.id}: renk yazıldı · şimdi {i + 1}/{len(ADIMLAR)} · {kimde} · {is_}"); tablo_yaz(videolar([]))
    elif o.komut == 'iste':
        v = Video(o.video); d = kayit(v); a = d.setdefault('akis', {}); el = a.setdefault('elle', [])
        if o.is_ not in el: el.append(o.is_)
        kayit_yaz(v, d); v.gunluk(f'istendi: {o.is_} (kilit atlandı)'); print(f"{v.id}: istendi · {o.is_}; akış sırası gelmeden çizer")
    else: ap.print_help()


if __name__ == '__main__':
    main()
