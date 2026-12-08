#!/usr/bin/env python3
# hamkes.py: ContentOS ham kesim motoru. Ayrıntı: OKU.md.
#   durum [VIDEO ...]                         videoların aşamaları
#   calis [VIDEO ...] [--sure SN] [--cizim-yok] [--den ASAMA]
#                                             sıradaki (ya da verilen) videoları aşama aşama işler; bütçe verilirse kaldığı yerden sürer
#                                             --yalniz dokum,denetim: yalnız bu aşamalar (bulutta döküm için)
#   kur VIDEO KAYNAK_KLASORU [--ana AD] [--ses DOSYA] [--script DOSYA] [--cikti KLASOR] [--ad CIKTI_ADI] [--tek-kamera ETIKET] [--yeniden]
#                                             ham.json'u kaynak klasördeki dosyalardan kurar; --tek-kamera: klasördeki bütün videolar
#                                             tek kameranın ardışık kayıtları (ad sırasıyla tek zaman çizgisi)
#   sahiplen VIDEO KESILMIS_KLASOR [--kaynak HAM_KLASOR] [--not ACIKLAMA]
#                                             başka hatta kesilmiş videoyu yeniden kesmeden kayda alır (kurgu/kesim_aralik.json ve
#                                             dokum_kesilmis.jsonl yerinde olmalı)
#   dokum WAV CIKTI.jsonl [--sure SN]         tek bir sesi döker (örneğin bulutta)
import sys, os, argparse, json, time, traceback
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from hk.ortak import Video, Butce, videolar_sirada, joku, jyaz, parmak, simdi, MOTOR, VIDEOLAR, nfc, yol_coz, HOTWORDS, MAC, SIRA_DOSYASI
from hk import ses, es, dokum, karar, aralik, denetim, cizim, fin, kontrol, kayit

ASAMALAR = [('ses', ses, 'Ses', []), ('es', es, 'Eşleme', ['ses']), ('dokum', dokum, 'Döküm', ['es']), ('karar', karar, 'Karar', ['dokum']),
            ('aralik', aralik, 'Aralık', ['karar', 'es']), ('denetim', denetim, 'Denetim', ['aralik']), ('cizim', cizim, 'Çizim', ['aralik']),
            ('fin', fin, 'Ses ve dosya', ['cizim']), ('kontrol', kontrol, 'Kare denetimi', ['fin']), ('kayit', kayit, 'Kayıt', ['kontrol', 'denetim'])]
AD = {a[0]: a for a in ASAMALAR}
CIZIM = {'cizim', 'fin', 'kontrol', 'kayit'}
EN_AZ = {'ses': 20, 'es': 30, 'dokum': 40, 'karar': 20, 'aralik': 60, 'denetim': 40, 'cizim': 60, 'fin': 90, 'kontrol': 100, 'kayit': 10}   # 30 dk'lık video için


def en_az(v, ad):
    """bütçeli çalışmada aşamanın başlaması için gereken süre; kısa videoda orantılı azalır."""
    b = joku(v.ses_bilgi(v.ana['ad'])) or {}
    oran = min(1.0, max(0.1, (b.get('ses') or {}).get('sure', 1800) / 1800))
    return EN_AZ[ad] * oran + 5


def pm_of(v, mod):
    try: return parmak(*mod.girdiler(v))
    except Exception: return None


def tamam_mi(v, ad, kay=None):
    if v.ayar.get('sahiplenildi'): return True                  # başka hatta kesilmiş, kayda alınmış video: yeniden kesilmez
    kay = kay if kay is not None else v.asamalar(); r = kay.get(ad)
    return bool(r and r.get('durum') == 'tamam' and r.get('parmak') == pm_of(v, AD[ad][1]))


def sira_yaz(Vs):
    s = [f'# Ham kesim sırası · {simdi()}', '', '| Video | Aşama | Durum | Not |', '|---|---|---|---|']
    for v in Vs:
        kay = v.asamalar(); son = None
        for ad, mod, et, _ in ASAMALAR:
            if not tamam_mi(v, ad, kay): son = (ad, et, kay.get(ad)); break
        if son is None: s.append(f'| {v.id} | bitti | tamam | {(kay.get("kayit") or {}).get("ozet", "")} |')
        else:
            ad, et, r = son; s.append(f"| {v.id} | {et} | {(r or {}).get('durum', 'sırada')} | {((r or {}).get('ozet') or '')[:160]} |")
    try: open(SIRA_DOSYASI, 'w').write('\n'.join(s) + '\n')
    except Exception: pass


def calis_hepsi(vids, butce, cizim_yok=False, den=None, yalniz=None):
    Vs = []
    for x in vids:
        try: Vs.append(Video(x))
        except Exception as e: print(f'{x}: açılamadı ({e})')
    if den:
        i0 = [a[0] for a in ASAMALAR].index(den)
        for v in Vs:
            kay = v.asamalar()
            for ad, mod, et, _ in ASAMALAR[i0:]:
                if ad in kay:
                    if hasattr(mod, 'temizle'): mod.temizle(v)
                    kay.pop(ad)
            jyaz(v.i('asamalar.json'), kay)
    durdu = False; ilerledi = True; denendi = set()   # bu çağrıda bekleyen ya da hata veren aşama yeniden denenmez
    while ilerledi and not durdu and butce.yeter(20):
        ilerledi = False
        for ad, mod, et, bag in ASAMALAR:
            if cizim_yok and ad in CIZIM: continue
            if yalniz and ad not in yalniz: continue
            for v in Vs:
                if not butce.yeter(20): durdu = True; break
                kay = v.asamalar()
                if not yalniz and not all(tamam_mi(v, b, kay) for b in bag): continue
                pm = pm_of(v, mod); r = kay.get(ad)
                if r and r.get('durum') == 'tamam' and r.get('parmak') == pm: continue
                if r and r.get('durum') == 'hata' and r.get('parmak') == pm and r.get('deneme', 0) >= 2: continue
                if (v.id, ad) in denendi: continue
                if butce.sinirli() and not butce.yeter(en_az(v, ad)): durdu = True; break
                if r and r.get('parmak') != pm and hasattr(mod, 'temizle'): mod.temizle(v)
                t0 = time.time()
                try: d, msg = mod.calis(v, butce)
                except Exception as e:
                    d, msg = 'hata', f'{type(e).__name__}: {e}'; v.gunluk(traceback.format_exc())
                kayit_ = dict(durum=d, parmak=pm, zaman=simdi(), sure_sn=round(time.time() - t0), ozet=msg)
                if d == 'hata': kayit_['deneme'] = (r or {}).get('deneme', 0) + 1 if (r or {}).get('parmak') == pm else 1
                v.asama_yaz(ad, kayit_); v.gunluk(f'{ad} {d}: {msg}')
                print(f'{v.id} · {et}: {msg}', flush=True)
                if d == 'tamam': ilerledi = True
                elif d in ('bekliyor', 'hata'): denendi.add((v.id, ad))
                if d == 'suruyor': durdu = True; break
            if durdu: break
        sira_yaz(Vs)
    sira_yaz(Vs)
    kalan = []
    for v in Vs:
        for ad, mod, et, _ in ASAMALAR:
            if cizim_yok and ad in CIZIM: continue
            if yalniz and ad not in yalniz: continue
            if not tamam_mi(v, ad):
                r = v.asamalar().get(ad) or {}; kalan.append(f"{v.id}: {et} ({r.get('durum', 'sırada')})"); break
    print('SIRA:', ' | '.join(kalan) if kalan else 'hepsi bitti', f'| {butce.gecen():.0f} sn', flush=True)
    return not kalan


def durum_yaz(vids):
    for x in vids:
        try: v = Video(x)
        except Exception as e: print(f'{x}: {e}'); continue
        kay = v.asamalar(); parca = []
        for ad, mod, et, _ in ASAMALAR:
            r = kay.get(ad)
            if tamam_mi(v, ad, kay): parca.append(f'{et} ✓')
            elif r: parca.append(f"{et}: {r.get('durum')} ({(r.get('ozet') or '')[:90]})"); break
            else: parca.append(f'{et}: sırada'); break
        print(f'{v.id}: ' + ' · '.join(parca))


VIDEO_UZ = ('.mp4', '.mov', '.mxf')


def kur(vid, klasor, ana=None, ses_dosya=None, script=None, cikti=None, yeniden=False, tek=None, cikti_adi=None):
    p = os.path.join(VIDEOLAR, vid, 'ham.json')
    if os.path.exists(p) and not yeniden: print(f'{vid}: ham.json zaten var (değiştirmek için --yeniden)'); return
    k = yol_coz(klasor)
    if not os.path.isdir(k): print(f'kaynak klasör bulunamadı: {klasor}'); return
    dosyalar = sorted(f for f in os.listdir(k) if f.lower().endswith(VIDEO_UZ) and 'kesilmiş' not in nfc(f) and not f.startswith('.'))
    kam = []; sayac = 1
    if tek and dosyalar:   # bütün videolar tek kameranın ardışık kayıtları, ad sırasıyla (2 Ara 2026)
        et = nfc(tek); kam.append(dict(ad={'ön': 'on'}.get(et, et), etiket=et, dosya=dosyalar if len(dosyalar) > 1 else dosyalar[0]))
    for f in ([] if tek else dosyalar):
        n = nfc(f).lower()
        if 'yan' in n: ad, et = 'yan', 'yan'
        elif 'ön' in n or ' on' in n or 'front' in n: ad, et = 'on', 'ön'
        else: ad, et = f'k{sayac}', f'kamera {sayac}'; sayac += 1
        if any(x['ad'] == ad for x in kam): ad, et = f'{ad}{sayac}', f'{et} {sayac}'; sayac += 1
        kam.append(dict(ad=ad, etiket=et, dosya=f))
    if not kam: print('kaynak klasörde video yok'); return
    sec = next((x for x in kam if x['ad'] == ana), None) or next((x for x in kam if x['ad'] == 'yan'), None) or kam[0]
    sec['ana'] = True
    if script is None:
        pdf = [f for f in sorted(os.listdir(k)) if f.lower().endswith('.pdf')]; script = pdf[0] if pdf else None
    d = dict(kaynak_klasor=klasor, kameralar=kam, ses=({'dosya': ses_dosya} if ses_dosya else {'kamera': sec['ad'], 'kanal': 0}), script=script,
             cikti_klasor=cikti, cikti_ad=nfc(cikti_adi or os.path.basename(klasor.rstrip('/'))).strip(), hotwords=HOTWORDS, sira=True)
    os.makedirs(os.path.join(VIDEOLAR, vid, 'kurgu'), exist_ok=True); jyaz(p, d)
    print(f"{vid}: ham.json kuruldu · kameralar: " + ', '.join(f"{x['etiket']} ({', '.join(x['dosya']) if isinstance(x['dosya'], list) else x['dosya']}){' ana' if x.get('ana') else ''}" for x in kam) +
          f" · ses: {ses_dosya or sec['etiket'] + ' kameranın sesi'} · script: {script or 'yok'}")


def sahiplen(vid, kesilmis, kaynak=None, aciklama=None):
    """Başka hatta kesilmiş videoyu (kameraların kesilmiş dosyaları, kesilmiş ses, kurgu/kesim_aralik.json ve dokum_kesilmis.jsonl)
    yeniden kesmeden motorun kaydına alır: ham.json'u kurar, kare sayılarını doğrular, haritanın okuyacağı 16 kHz sesi yazar."""
    import subprocess
    vk = os.path.join(VIDEOLAR, vid); kur_ = os.path.join(vk, 'kurgu'); p = os.path.join(vk, 'ham.json')
    ar = joku(os.path.join(kur_, 'kesim_aralik.json'))
    if not ar or 'aralik' not in ar or 'fps' not in ar: print(f'{vid}: kurgu/kesim_aralik.json yok ya da eksik (fps, aralik)'); return
    if not os.path.exists(os.path.join(kur_, 'dokum_kesilmis.jsonl')): print(f'{vid}: kurgu/dokum_kesilmis.jsonl yok'); return
    k = yol_coz(kesilmis)
    if not os.path.isdir(k): print(f'kesilmiş klasör bulunamadı: {kesilmis}'); return
    ses_d = [f for f in os.listdir(k) if nfc(f).endswith(' - kesilmiş ses.wav')]
    if len(ses_d) != 1: print(f'kesilmiş ses bulunamadı («<ad> - kesilmiş ses.wav»): {ses_d}'); return
    ad = nfc(ses_d[0])[:-len(' - kesilmiş ses.wav')]
    kam = []
    for f in sorted(os.listdir(k)):
        n = nfc(f)
        if n.startswith(ad + ' ') and n.endswith(' - kesilmiş.mp4'):
            et = n[len(ad) + 1:-len(' - kesilmiş.mp4')]
            kam.append(dict(ad={'ön': 'on'}.get(et, et.replace(' ', '_')), etiket=et, dosya=''))
    if not kam: print('kesilmiş video bulunamadı («<ad> <kamera> - kesilmiş.mp4»)'); return
    fn, fd = (int(x) for x in ar['fps'].split('/')); N = sum(n for _, n in ar['aralik'])
    for x in kam:
        yol = os.path.join(k, next(f for f in os.listdir(k) if nfc(f) == f"{ad} {x['etiket']} - kesilmiş.mp4"))
        nb = subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries', 'stream=nb_frames', '-of', 'csv=p=0', yol],
                            capture_output=True, text=True).stdout.strip().strip(',')
        if nb != str(N): print(f"{x['etiket']}: dosyada {nb} kare, kesim aralıklarında {N}; kayda alınmadı"); return
    eski = joku(p) or {}
    sec = next((x for x in kam if x['ad'] == 'yan'), kam[0]); sec['ana'] = True
    for x in kam:                                            # ham dosya adları eski kayıtta varsa korunur
        e = next((y for y in eski.get('kameralar', []) if y['ad'] == x['ad']), None)
        if e: x['dosya'] = e.get('dosya', '')
    d = dict(eski, kaynak_klasor=kaynak or eski.get('kaynak_klasor') or kesilmis, kameralar=kam, ses=eski.get('ses') or {'kamera': sec['ad'], 'kanal': 0},
             cikti_klasor=kesilmis, cikti_ad=ad, hotwords=eski.get('hotwords', HOTWORDS), sira=eski.get('sira', True),
             sahiplenildi=dict(tarih=simdi(), kare=N, aciklama=aciklama or 'başka hatta kesildi; motor yeniden kesmez'))
    os.makedirs(os.path.join(kur_, 'ham_is'), exist_ok=True); jyaz(p, d)
    w16 = os.path.join(kur_, 'ham_is', 'kesilmis_16k.wav')
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', os.path.join(k, ses_d[0]), '-ac', '1', '-ar', '16000', '-c:a', 'pcm_s16le', w16 + '.yazilir.wav'], check=True)
    os.replace(w16 + '.yazilir.wav', w16)
    print(f"{vid}: kayda alındı · «{ad}» · kameralar: " + ', '.join(x['etiket'] for x in kam) + f" · {N} kare ({N * fd / fn / 60:.2f} dk) · ham kesim yeniden yapılmaz")


def main():
    ap = argparse.ArgumentParser(prog='hamkes.py')
    sp = ap.add_subparsers(dest='komut')
    a = sp.add_parser('durum'); a.add_argument('video', nargs='*')
    a = sp.add_parser('calis'); a.add_argument('video', nargs='*'); a.add_argument('--sure', type=float); a.add_argument('--cizim-yok', action='store_true'); a.add_argument('--den'); a.add_argument('--yalniz', help='virgüllü aşama listesi, bağımlılık bakılmaz (örneğin bulutta: dokum,denetim)')
    a = sp.add_parser('kur'); a.add_argument('video'); a.add_argument('klasor'); a.add_argument('--ana'); a.add_argument('--ses'); a.add_argument('--script'); a.add_argument('--cikti'); a.add_argument('--yeniden', action='store_true'); a.add_argument('--ad', dest='cikti_adi'); a.add_argument('--tek-kamera', dest='tek')
    a = sp.add_parser('sahiplen'); a.add_argument('video'); a.add_argument('kesilmis'); a.add_argument('--kaynak'); a.add_argument('--not', dest='aciklama')
    a = sp.add_parser('dokum'); a.add_argument('wav'); a.add_argument('cikti'); a.add_argument('--sure', type=float); a.add_argument('--hotwords', default=HOTWORDS)
    o = ap.parse_args()
    if o.komut == 'durum': durum_yaz(o.video or videolar_sirada())
    elif o.komut == 'calis':
        vids = o.video or videolar_sirada()
        if not vids:
            print('sırada video yok (videolar/<id>/ham.json)'); sira_yaz([]); return
        calis_hepsi(vids, Butce(o.sure), cizim_yok=o.cizim_yok, den=o.den, yalniz=set(o.yalniz.split(',')) if o.yalniz else None)
    elif o.komut == 'kur': kur(o.video, o.klasor, o.ana, o.ses, o.script, o.cikti, o.yeniden, o.tek, o.cikti_adi)
    elif o.komut == 'sahiplen': sahiplen(o.video, o.kesilmis, o.kaynak, o.aciklama)
    elif o.komut == 'dokum': print(*dokum.dok(o.wav, o.cikti, o.hotwords, Butce(o.sure)))
    else: ap.print_help()


if __name__ == '__main__':
    main()
