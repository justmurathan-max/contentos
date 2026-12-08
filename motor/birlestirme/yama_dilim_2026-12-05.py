#!/usr/bin/env python3
"""birlestir.py yaması (5 Ara 2026): 4K bölümün dilimlerle kodlanması. Mac'teki çalışma alanı başka işlerle yüklüyken 60 saniyelik 4K
bölümün kodlaması 160 sn'yi geçti, çağrı süreye sığmadı (15 Dakika 4K, 5 Ara 22:45). Tahmini süresi DILIM_SN'yi aşan 4K bölüm (ve ekleme)
dilimlere bölünür: her dilim aynı süzgeçle, çıkışta trim ile ayrı kodlanır, sonra akış kopyasıyla bölüm dosyası olur. Dilim yarıda kalırsa
sonraki çağrı kaldığı dilimden sürer. Bölümün parmağı ve adı değişmez (eski bölümler geçerli kalır); 1080p'ye dokunulmaz.
Ayrıca eklemenin slayt ara dosyası parmağıyla saklanır (her çağrıda yeniden çizilmesin).
Kullanım (birlestirme klasöründe, yedek önceden alınmış olmalı): python3 yama_dilim_2026-12-05.py"""
import os
KL = os.path.dirname(os.path.abspath(__file__))
YOL, OKU = os.path.join(KL, 'birlestir.py'), os.path.join(KL, 'OKU.md')
s = open(YOL).read()
assert 'def dilimli_kodla' not in s, 'yama zaten uygulanmış'


def degis(eski, yeni):
    global s
    assert s.count(eski) == 1, (s.count(eski), eski[:90])
    s = s.replace(eski, yeni)


# 1) bolum_ciz: uzun 4K bölüm dilimlerle
degis("""        if not (r and r.get('parmak') == pm and os.path.exists(p)):
            tahmin = (b - a) / hiz(v, f"bolum_{T['cz']}", 30.0 if T['cz'] == '1080p' else 6.0) + 5
            if not butce.yeter(tahmin + 5) and (cizilen or not butce.yeter(0.5 * tahmin)): return False, out, cizilen
""", """        if not (r and r.get('parmak') == pm and os.path.exists(p)):
            tahmin = (b - a) / hiz(v, f"bolum_{T['cz']}", 30.0 if T['cz'] == '1080p' else 6.0) + 5
            if T['cz'] == '4K' and tahmin > DILIM_SN:                 # yavaş ya da yüklü makine: dilimlerle (5 Ara 2026)
                hazir, cizilen = dilimli_kodla(v, T, [x for g in giris for x in g], fl, son, kod, pm, p, b - a, butce, log, cizilen, f'bölüm {a}–{b}')
                if not hazir: return False, out, cizilen
                out.append((p, b - a, pm)); g0 += T['B']; continue
            if not butce.yeter(tahmin + 5) and (cizilen or not butce.yeter(0.5 * tahmin)): return False, out, cizilen
""")

# 2) dilimli kodlama (bolum_ciz'den önce)
degis("""def bolum_ciz(v, T, k0, k1, butce, log):
""", """DILIM_SN = 90          # 4K bölüm (ya da ekleme) kodlamasının tahmini bundan uzunsa dilimlerle kodlanır (5 Ara 2026)


def dilimli_kodla(v, T, giris, fl, son, kod, pm, p, n, butce, log, cizilen, ad):
    \"\"\"uzun kodlamayı dilimlere böler: her dilim aynı süzgeç çizgesiyle, çıkışta trim ile ayrı dosyaya kodlanır (her biri ayrı çağrıya
    sığar; yarıda kalırsa kaldığı dilimden sürer), sonra akış kopyasıyla p'de birleşir. Dilim boyu ilk seferde seçilir, p + '.dilim.json'da
    saklanır. giris: düz ffmpeg girdi listesi; fl: süzgeç çizgesi, son: çıkış etiketi. Dönüş: (hazır mı, çizilen sayısı).\"\"\"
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
        f.write(''.join("file '" + f'{p}.d{i:02d}.mp4'.replace("'", "'\\\\''") + "'\\n" for i in range(len(dilimler))))
    gec = p + '.yazilir.mp4'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', liste, '-c', 'copy', gec], check=True)
    k = berk.kare_say(gec)
    if k != n: raise RuntimeError(f'{ad}: dilimlerden {k} kare çıktı, {n} bekleniyordu')
    os.replace(gec, p); jyaz(p + '.json', dict(parmak=pm, kare=n, dilim=len(dilimler), tarih=simdi()))
    log(f'  {ad}: {len(dilimler)} dilim birleşti, {n} kare')
    return True, cizilen


def bolum_ciz(v, T, k0, k1, butce, log):
""")

# 3) ekleme_ciz: dilimler ve slayt ara dosyasının saklanması
degis("""        if not (r and r.get('parmak') == pm and os.path.exists(p)):
            tahmin = n / hiz(v, f"bolum_{T['cz']}", 30.0 if T['cz'] == '1080p' else 6.0) + 10
            if not butce.yeter(tahmin + 5) and (cizilen or not butce.yeter(0.5 * tahmin)): return False, out, cizilen
            t0 = time.time()
            if e.get('slayt'):
                import duzen
                S = [dict(f=0, dosya=e['slayt'], parmak=e['parmak'])]
                if e.get('gecis'): S = [dict(f=-10 ** 6, dosya=e['slayt'], parmak=e['parmak'])] + [dict(S[0], tur=e['gecis'])]
                D = duzen.Duzen(S, W, H, T['FN'] / T['FD'], oran=T['split_oran'])
                ara = is_(v, f"parca_{T['cz']}", f"e_{e['id']}_{a:06d}_{b:06d}.mp4")
                yazilan, _ = berk.ciz_slayt(a, b, D, W, H, T['FN'], T['FD'], ara, crf=c['ara_crf'])
                if yazilan != n: raise RuntimeError(f"ekleme {e['id']} {a}–{b}: {yazilan}/{n} kare çizilebildi")
                giris = ara
            else:
                giris = e['dosya']
""", """        if not (r and r.get('parmak') == pm and os.path.exists(p)):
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
""")

compile(s, YOL, 'exec')
open(YOL, 'w').write(s)
o = open(OKU).read()
if '## 4K bölüm dilimleri' not in o:
    open(OKU, 'a').write("""
## 4K bölüm dilimleri (5 Ara 2026)

Mac'teki çalışma alanı başka işlerle yüklüyken 60 saniyelik 4K bölümün kodlaması 160 sn'yi geçti; çağrı süreye sığmayınca yarıda kesildi ve
bölüm hiç bitmedi (15 Dakika 4K). Tahmini kodlama süresi `DILIM_SN`'yi (90 sn) aşan 4K bölüm ve ekleme artık dilimlerle kodlanır
(`dilimli_kodla`): her dilim aynı süzgeç çizgesiyle, çıkışta `trim` ile ayrı dosyaya (`b_…mp4.dNN.mp4`) kodlanır, yarıda kalan iş kaldığı
dilimden sürer (`b_…mp4.dilim.json`: dilim boyu ve bitenler), dilimler akış kopyasıyla bölüm dosyasında birleşir. Bölümün adı ve parmağı
değişmez, önceki bölümler geçerli kalır; 1080p'de dilim kullanılmaz. Dilim boyu ölçülen hızla yaklaşık 60 sn'lik iş. Eklemenin slayt ara dosyası
parmağıyla saklanır (`parca_4K/e_…mp4.json`). Yedek: `birlestir_onceki_2026-12-05_dilim.py`.
""")
print('yama uygulandı')
