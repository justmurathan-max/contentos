#!/usr/bin/env python3
"""birlestir.py yaması (5 Ara 2026): zaman çizgisi. Ayarda `kapsam` [a, b] (videonun planın içindeki başı ve sonu) ve `eklemeler`
[{id, kare, sure, slayt | —, gecis}] (planın bir karesinde araya giren, kaynakta olmayan görüntü: tam ekran slayt ya da klip).
Yalnız ayarında kapsam ya da eklemeler olan videoyu etkiler; öbür videoların tarifi, parmağı ve çizimi aynı kalır.
Kullanım (birlestirme klasöründe, yedek önceden alınmış olmalı): python3 yama_zaman_2026-12-05.py"""
import os
KL = os.path.dirname(os.path.abspath(__file__))
YOL, OKU = os.path.join(KL, 'birlestir.py'), os.path.join(KL, 'OKU.md')
s = open(YOL).read()
assert 'def zaman_kur' not in s, 'yama zaten uygulanmış'


def degis(eski, yeni):
    global s
    assert s.count(eski) == 1, (s.count(eski), eski[:90])
    s = s.replace(eski, yeni)


# 1) başlık: ayarın yeni alanları
degis("# kaynak_kaydirma {kamera: {kare, dosya_kare}}: kaynağın ilk `kare` karesi atlanır (dosya_kare tutmazsa hata; 30 Kas 2026).\n",
      "# kaynak_kaydirma {kamera: {kare, dosya_kare}}: kaynağın ilk `kare` karesi atlanır (dosya_kare tutmazsa hata; 30 Kas 2026).\n"
      "# Zaman çizgisi (5 Ara 2026): kapsam [a, b] (planın kareleri: video a'da başlar, b'de biter), eklemeler [{id, kare, sure, slayt, gecis}]\n"
      "# (planın `kare`sinde `sure` karelik görüntü araya girer: tam ekran slayt, kurgu/slaytlar'da; slayt yoksa klip kurgu/sahneler/<id>.mp4;\n"
      "# gecis: slaydın girişi, duzen.TUR). Böyle videoda sürümün kareleri, kesit saniyeleri ve ses (ayardaki karışım) çıkışın zamanındadır.\n")

# 2) tarif: zaman çizgisi kurulur; T['N'] çıkışın kare sayısı olur (planınki T['N_kaynak'])
degis("""    T['devir'] = [dict(id=s['id'], **K.devir(s['f0'], onceki['s0'], zoom, fps, onceki.get('kamera') or kam))
                  for onceki, s in zip(sira, sira[1:]) if s['tip'] == 'yan' and onceki['tip'] == 'berk']
    return T
""", """    T['devir'] = [dict(id=s['id'], **K.devir(s['f0'], onceki['s0'], zoom, fps, onceki.get('kamera') or kam))
                  for onceki, s in zip(sira, sira[1:]) if s['tip'] == 'yan' and onceki['tip'] == 'berk']
    zaman, n_cikis = zaman_kur(v, A, T, hata, uyari)
    if zaman is not None: T['zaman'] = zaman; T['N_kaynak'] = N; T['N'] = n_cikis
    return T


# ------------------------------------------------------------------ zaman çizgisi (5 Ara 2026)
def zaman_kur(v, A, T, hata, uyari):
    \"\"\"çıkışın zaman çizgisi: ayardaki kapsam [a, b] ve eklemeler [{id, kare, sure, slayt, gecis}]. Dönüş: (None, N) ya da
    ([{tur: 'kaynak', a, b, o} | {tur: 'ekleme', id, n, o, kare, slayt | dosya, parmak, gecis, ...}], çıkışın kare sayısı);
    a, b planın (kaynağın) kareleri, o çıkıştaki başlangıç karesi.\"\"\"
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
    \"\"\"çıkışın [o0, o1) aralığı: [('kaynak', z, a, b)] planın kareleri ya da [('ekleme', z, c0, c1)] eklemenin kendi kareleri.\"\"\"
    out = []
    for z in T['zaman']:
        n = z['b'] - z['a'] if z['tur'] == 'kaynak' else z['n']
        x0, x1 = max(o0, z['o']), min(o1, z['o'] + n)
        if x0 >= x1: continue
        if z['tur'] == 'kaynak': out.append(('kaynak', z, z['a'] + x0 - z['o'], z['a'] + x1 - z['o']))
        else: out.append(('ekleme', z, x0 - z['o'], x1 - z['o']))
    return out


def kaynak_parcalari(T, k0, k1):
    \"\"\"parcalar, zaman çizgisini bilerek: zaman çizgili videoda [k0, k1) çıkışın zamanıdır.\"\"\"
    if not T.get('zaman'): return parcalar(T, k0, k1)
    return [x for t_, z, a, b in zaman_parcalari(T, k0, k1) if t_ == 'kaynak' for x in parcalar(T, a, b)]


def iz_aralik(v, T, k0, k1, butce=None, log=None, hazirla=True):
    \"\"\"iz_uygula, zaman çizgisini bilerek: zaman çizgili videoda [k0, k1) çıkışın zamanıdır, kaynak parçalarına bölünür.\"\"\"
    if not T.get('zaman'): return iz_uygula(v, T, k0, k1, butce, log, hazirla)
    for t_, z, a, b in zaman_parcalari(T, k0, k1):
        if t_ == 'kaynak' and not iz_uygula(v, T, a, b, butce, log, hazirla): return False
    return True
""")

# 3) tarif parmağı: zaman çizgisi girer (zaman çizgisi olmayan videonun parmağı aynı kalır)
degis("""    if T['ust'] and izgara(T): d['katman_hiza'] = 2
    return kucuk_parmak(d)
""", """    if T['ust'] and izgara(T): d['katman_hiza'] = 2
    if T.get('zaman'): d['zaman'] = [{a_: b_ for a_, b_ in z.items() if a_ not in ('dosya', 'slayt')} for z in T['zaman']]
    return kucuk_parmak(d)
""")

# 4) eklemenin bölümü ve zaman çizgili çizim (bolum_ciz'den sonra)
degis("""        out.append((p, b - a, pm)); g0 += T['B']
    return True, out, cizilen
""", """        out.append((p, b - a, pm)); g0 += T['B']
    return True, out, cizilen


def ekleme_ciz(v, T, e, c0, c1, butce, log):
    \"\"\"eklemenin [c0, c1) kareleri, bölüm ızgarasında (B kare) ve bölümlerle aynı kodlamayla (akış kopyasıyla art arda konur).
    Slayt eklemesi motorun tam ekran slaydıyla çizilir (planın slaydıyla aynı görünüm); gecis varsa slayt o geçişle girer.
    Dönüş: (hepsi hazır mı, [(dosya, kare, parmak)], çizilen sayısı).\"\"\"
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
    \"\"\"zaman çizgili video (5 Ara 2026): çıkışın [k0, k1) aralığı kaynak parçalarına ve eklemelere bölünür. Kaynak parçaları planın
    karelerinde çizilir (parça ve bölüm önbelleği öbür çizimlerle ortak), eklemeler araya girer; ses ayardaki karışımdan, çıkışın
    zamanında. Dönüş calis gibi.\"\"\"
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
""")

# 5) calis: zaman çizgili video kendi yolundan
degis("""    T = tarif(v, cz, yer_tutucu); denetim_yaz(v, T)
    if T['hata']: return 'bekliyor', f"çizilemiyor: {T['hata'][0]}" + (f' (+{len(T["hata"]) - 1} sorun; kurgu/birlestir_denetim.txt)' if len(T['hata']) > 1 else '')
""", """    T = tarif(v, cz, yer_tutucu); denetim_yaz(v, T)
    if T['hata']: return 'bekliyor', f"çizilemiyor: {T['hata'][0]}" + (f' (+{len(T["hata"]) - 1} sorun; kurgu/birlestir_denetim.txt)' if len(T['hata']) > 1 else '')
    if T.get('zaman'): return calis_zaman(v, tur, T, kesit, butce, log, hizli)
""")

# 6) ses değişimi, güncellik ve durum: yüz izi ve parçalar zaman çizgisini bilerek
degis("    if not iz_uygula(v, T, k0, k1, hazirla=False): return 'bekliyor', 'yüz izi eksik; önce çizimle tamamlanmalı'\n",
      "    if not iz_aralik(v, T, k0, k1, hazirla=False): return 'bekliyor', 'yüz izi eksik; önce çizimle tamamlanmalı'\n")
degis("        if not iz_uygula(v, T, k0, k1, hazirla=False): return False\n",
      "        if not iz_aralik(v, T, k0, k1, hazirla=False): return False\n")
degis("""    izli = iz_uygula(v, T, 0, T['N'], hazirla=False); denetim_yaz(v, T)
    b = parcalar(T, 0, T['N']); berkler = [x for x in b if x[0] in CIZILEN]
""", """    izli = iz_aralik(v, T, 0, T['N'], hazirla=False); denetim_yaz(v, T)
    b = kaynak_parcalari(T, 0, T['N']); berkler = [x for x in b if x[0] in CIZILEN]
""")

compile(s, YOL, 'exec')
open(YOL, 'w').write(s)

o = open(OKU).read()
if '## Zaman çizgisi' not in o:
    open(OKU, 'a').write("""
## Zaman çizgisi: kapsam ve ekleme (5 Ara 2026)

Ayar `kapsam: [a, b]` videoyu planın a. karesinde başlatır, b. karesinde bitirir. Ayar `eklemeler: [{id, kare, sure, slayt, gecis}]` planın
`kare`sinde `sure` karelik görüntüyü araya koyar: `slayt` verilirse tam ekran slayt (dosya `kurgu/slaytlar`da, motorun tam ekran slaydıyla
çizilir; `gecis` slaydın girişi, `duzen.TUR`: A2 kesme + yumuşak oturma), verilmezse klip `kurgu/sahneler/<id>.mp4` (4K'da `<id>_4K.mp4`).
Böyle videoda sürümün kare sayısı (`T['N']`), `--kesit` saniyeleri, kayıttaki `kesit` ve ses çıkışın zamanındadır; planın kare sayısı
`T['N_kaynak']`. Ayardaki `ses` zaman çizgisine göre kurulmuş karışım olmalı (ekleme sesi araya girmiş, kapsamın dışı atılmış).

Çizim: çıkışın aralığı kaynak parçalarına ve eklemelere bölünür (`zaman_parcalari`). Kaynak parçaları planın karelerinde çizilir; parça ve
bölüm önbelleği öbür çizimlerle ortaktır (bölüm ızgarası planın karesinden). Ekleme kendi bölüm ızgarasında, bölümlerle aynı kodlamayla
`bolum_<cz>/e_<id>_<a>_<b>.mp4` olur; hepsi akış kopyasıyla art arda konur. Tarif parmağına zaman çizgisi girer; zaman çizgisi olmayan
videonun parmağı ve çizimi değişmedi. Hızlı birleştirme zaman çizgili videoda yok.

Eklemeyle aynı karede planda bir slayt giriyorsa girişi eklemeye verilir (`gecis`), planda o slayt kesmeyle girer: yoksa ekleme bitince
slaydın girişi yeniden oynar. İlk kullanım: 15 Dakika (sunum), «Bana 19 dakikanızı ayırın»dan başlar (kapsam 588. kare), demo görüşmesi
24565. karede araya girer (1893 kare, s153_v2 slaydı, A2). Yedek: `birlestir_onceki_2026-12-05_zaman.py`.
""")
print('yama uygulandı')
