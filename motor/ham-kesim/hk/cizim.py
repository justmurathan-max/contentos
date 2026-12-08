# cizim.py: kameraların kesilmiş videosunu çizer. Kesim listesi parça parça 10 bit 4:2:2 H.264'e çizilir ve çıktının mdat'ına eklenir
# (kaldığı yerden sürer, geçici dosya küçük kalır); ses ve moov'u fin.py yazar. Aralıklar değişince eski parçalar (her biri anahtar kareyle
# başlar) olduğu gibi kopyalanır, yalnız karşılanamayan kareler yeniden çizilir (yama).
# 25 Kasım hattının is_kur.py, enc2.py ve yama4.py betiklerinden; kare hızı, çözünürlük ve yollar ayardan gelir.
import os, sys, json, time, subprocess, struct, shutil, platform
import numpy as np
from . import mp4lib as M
from .ortak import joku, jyaz, tmp_klasoru, MAC, ffmpeg_surum


def ortam():
    return f"{platform.system()}-{platform.machine()}-ffmpeg{'.'.join(map(str, ffmpeg_surum()))}"


def ENC(fn, threads):
    return ['-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-bf', '0', '-g', '30', '-pix_fmt', 'yuv422p10le', '-profile:v', 'high422',
            '-x264-params', 'aq-mode=3', '-colorspace', 'bt709', '-color_range', 'tv', '-threads', str(threads), '-video_track_timescale', str(fn)]


THREADS = (os.cpu_count() or 4) if MAC else 4


def _renk(yol):
    """kaynağın SAR'ı ve renk etiketleri (5 Ara 2026): siyah parça kaynaktan çizilen parçayla aynı avcC'yi versin diye siyah da bunlarla kodlanır."""
    r = subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries', 'stream=sample_aspect_ratio,color_primaries,color_transfer',
                        '-of', 'json', yol], capture_output=True, text=True)
    st = (json.loads(r.stdout or '{}').get('streams') or [{}])[0]
    return dict(sar=st.get('sample_aspect_ratio') or 'N/A', prim=st.get('color_primaries') or 'unknown', trc=st.get('color_transfer') or 'unknown')


def siyah_cmd(job, n, seg):
    """siyah parça kaynağın bir karesinden kurulur (döngüyle n kare, lutyuv ile siyah): kodlayıcının girdisi kaynaktan çizilen parçalarla
    aynı özellikte olur (SAR, renk, kroma yeri), avcC her ffmpeg sürümünde tutar (5 Ara 2026; lavfi siyahı Mac'teki ffmpeg 9'da tutmadı)."""
    FN, FD = job['fn'], job['fd']; yol = (job.get('srcs') or [[job['src']]])[0][0]
    return (['ffmpeg', '-v', 'error', '-y', '-ss', '%.6f' % (1.0 + 0.05 * FD / FN), '-i', yol, '-map', '0:v:0', '-an', '-sn', '-dn',
             '-vf', f'loop=loop={max(0, n - 1)}:size=1:start=0,lutyuv=y=minval:u=(minval+maxval)/2:v=(minval+maxval)/2,setpts=N/({FN}/{FD})/TB',
             '-frames:v', str(n)] + ENC(FN, THREADS) + [seg])


SEG_MAX = 1800 if MAC else 600


def parcali_eslem(v):
    """es aşamasının parçalı kamera eşlemesi (eslem_parcali.json): {kamera: {fn, fd, kare, parcalar: [{ilk, kare, c, k, t0, t1}]}}"""
    return (joku(v.i('eslem_parcali.json')) or {}).get('kameralar', {})


def _yuvarla(F, afn, afd, fn, fd):
    """ana kameranın F. karesinin (kesim zamanında) bu kameranın kare hızındaki karşılığı: round(F·afd·fn / (afn·fd)), yarım yukarı"""
    return (2 * F * afd * fn + afn * fd) // (2 * afn * fd)


def spans_parcali(ar, e, afn, afd):
    """parçalı kamera (5 Ara 2026): ana kameranın aralıkları bu kameranın kendi kare hızında. Kesimdeki [F, F+n) aralığı çıktıda
    [round(F·r), round((F+n)·r)) karesi olur (r = kameranın hızı / ana kameranın hızı; toplam kayma yok). Her çıktı karesinin anı ana kameranın
    zamanına çevrilir, dosyasının eşlemesiyle (t → t - (c + k t)) kameranın birleşik karesine; hiçbir dosyanın içinde olmayan kareler siyah."""
    fn, fd = e['fn'], e['fd']; P = e['parcalar']; sp = []; cum = 0
    def parca_of(t):
        return next((p for p in P if p['t0'] <= t < p['t1']), None)
    for f0, n in ar['aralik']:
        o0, o1 = _yuvarla(cum, afn, afd, fn, fd), _yuvarla(cum + n, afn, afd, fn, fd)
        ta = f0 * afd / afn - cum * afd / afn          # kesim zamanı → ana kameranın zamanı: t = ta + kesim zamanı
        j = o0
        while j < o1:
            t = ta + j * fd / fn; p = parca_of(t)
            if p is None:                               # dosya dışı: bir sonraki dosyanın başına ya da aralığın sonuna kadar siyah
                nxt = [q['t0'] for q in P if q['t0'] > t]
                jn = o1 if not nxt else min(o1, max(j + 1, int(-(-((min(nxt) - ta) * fn / fd) // 1))))
                sp.append(dict(k='black', n=jn - j)); j = jn; continue
            g = int(round((t - (p['c'] + p['k'] * t)) * fn / fd))
            son_t = min(ta + o1 * fd / fn, p['t1'])
            jn = min(o1, max(j + 1, int(-(-((son_t - ta) * fn / fd - 1e-9) // 1))))   # t < son_t olan son kareden sonrası
            g = max(g, p['ilk']); m = min(jn - j, p['ilk'] + p['kare'] - g)
            if m <= 0: sp.append(dict(k='black', n=jn - j)); j = jn; continue
            sp.append(dict(k='src', f=g, n=m)); j += m
        cum += n
    out = []                                            # komşu siyahları birleştir
    for s in sp:
        if out and s['k'] == 'black' and out[-1]['k'] == 'black': out[-1]['n'] += s['n']
        else: out.append(s)
    return out


def spans_of(v, kam):
    """ana kameranın kareleriyle aralıklardan bu kameranın kesim listesi; kaydın dışında kalan kareler siyah."""
    ar = joku(v.k('kesim_aralik.json'))
    afn, afd = (int(x) for x in ar['fps'].split('/'))
    pe = parcali_eslem(v).get(kam)
    if pe and kam != ar['eslem']['ana']: return _bol(spans_parcali(ar, pe, afn, afd), parcalar(v, kam))
    es = ar['eslem']['kameralar']
    e = es[kam]; fn, fd, kare = e['fn'], e['fd'], e['kare']
    if (fn, fd) != (afn, afd): raise RuntimeError(f'{kam}: kare hızı ana kameradan farklı ({fn}/{fd} ≠ {afn}/{afd}); bu sürüm desteklemiyor')
    sp = []
    for f0, n in ar['aralik']:
        if kam == ar['eslem']['ana']:
            assert 0 <= f0 and f0 + n <= kare, ('aralık kayıt dışında', f0, n); sp.append(dict(k='src', f=f0, n=n)); continue
        t = f0 * afd / afn; g0 = int(round((t - (e['c'] + e['k'] * t)) * fn / fd))
        if g0 < 0: sp.append(dict(k='black', n=min(n, -g0))); m = n - min(n, -g0); g0 = 0
        else: m = n
        if m > 0:
            ic = max(0, min(m, kare - g0))
            if ic > 0: sp.append(dict(k='src', f=g0, n=ic))
            if m - ic > 0: sp.append(dict(k='black', n=m - ic))
    return _bol(sp, parcalar(v, kam))


def parcalar(v, kam):
    """kameranın dosyaları [[yol, ilk kare, kare sayısı], ...]: tek dosyada bir eleman; ardışık dosyalarda (2 Ara 2026) sınırlar ses
    aşamasının kaydından (ses_<kam>.json, video.parcalar)."""
    k = v.kam(kam)
    if len(k['yollar']) > 1:
        pr = ((joku(v.ses_bilgi(kam)) or {}).get('video') or {}).get('parcalar')
        if not pr or [p['dosya'] for p in pr] != [os.path.basename(y) for y in k['yollar']]:
            raise RuntimeError(f'{kam}: dosya listesi ses aşamasının kaydıyla uyuşmuyor (ses aşaması yeniden çalışmalı)')
        return [[y, p['ilk'], p['kare']] for y, p in zip(k['yollar'], pr)]
    return [[k['yol'], 0, v.kare_bilgisi(kam)[2]]]


def konum(job, f):
    """zaman çizgisinin f. karesi: (dosya, dosyadaki kare, dosyanın bittiği kare). srcs'i olmayan eski işlerde tek dosya."""
    for yol, ilk, n in (job.get('srcs') or [[job['src'], 0, 1 << 62]]):
        if ilk <= f < ilk + n: return yol, f - ilk, ilk + n
    raise RuntimeError(f'{f}. kare kaynak dosyaların dışında')


def _bol(sp, srcs):
    """kaynak aralıklarını dosya sınırlarında böler: bir aralık iki dosyaya taşmaz."""
    if len(srcs) < 2: return sp
    out = []
    for s in sp:
        if s['k'] != 'src': out.append(s); continue
        f, n = s['f'], s['n']
        while n > 0:
            son = next((ilk + m for _y, ilk, m in srcs if ilk <= f < ilk + m), None)
            if son is None: raise RuntimeError(f'{f}. kare kaynak dosyaların dışında')
            k = min(n, son - f); out.append(dict(k='src', f=f, n=k)); f += k; n -= k
    return out


def _avcc_of(stsd):
    i = stsd.find(b'avcC'); sz = struct.unpack('>I', stsd[i - 4:i])[0]; return stsd[i - 4:i - 4 + sz]


class Is:
    """bir kameranın çizim işi: SD klasöründe job.json, idx.json, sizes.npy, sync.npy, avcc/ftyp/tmpl_moov."""
    def __init__(self, SD): self.SD = SD
    def var(self): return os.path.exists(f'{self.SD}/job.json')
    def job(self): return joku(f'{self.SD}/job.json')
    def load(self):
        p = f'{self.SD}/idx.json'
        if os.path.exists(p):
            return joku(p), np.load(f'{self.SD}/sizes.npy'), np.load(f'{self.SD}/sync.npy')
        return dict(pos=[0, 0], pieces=[], nframes=0, data_bytes=0, ftyp_len=0, fps=11.0, done=False), np.zeros(0, dtype=np.int64), np.zeros(0, dtype=np.int64)
    def save(self, ix, sizes, sync):
        np.save(f'{self.SD}/sizes.tmp.npy', sizes); os.replace(f'{self.SD}/sizes.tmp.npy', f'{self.SD}/sizes.npy')
        np.save(f'{self.SD}/sync.tmp.npy', sync); os.replace(f'{self.SD}/sync.tmp.npy', f'{self.SD}/sync.npy')
        jyaz(f'{self.SD}/idx.json', ix, girinti=None)
    def video_bitti(self):
        if not self.var() or not os.path.exists(f'{self.SD}/idx.json'): return False
        return joku(f'{self.SD}/idx.json')['pos'][0] >= len(self.job()['spans'])


def kur(v, kam, SD):
    os.makedirs(SD, exist_ok=True)
    fn, fd, kare, w, h = v.kare_bilgisi(kam['ad'])
    jyaz(f'{SD}/job.json', dict(name=f"{v.id}_{kam['ad']}", src=kam['yol'], srcs=parcalar(v, kam['ad']), out=v.cikti(kam['etiket']), spans=spans_of(v, kam['ad']),
                                fn=fn, fd=fd, genislik=w, yukseklik=h, ortam=ortam(), renk=_renk(kam['yol'])))


def ciz(I, butce, msgs):
    """enc2: işin kalan karelerini parça parça çizer. Dönen: bu çağrıda çizilen kare."""
    job = I.job(); SD = I.SD; FN, FD = job['fn'], job['fd']; DELTA = FD; TMP = tmp_klasoru()
    ix, sizes, sync = I.load(); spans = job['spans']; did = 0; T0 = time.time()
    while ix['pos'][0] < len(spans):
        si, off = ix['pos']; sp = spans[si]; rem = sp['n'] - off
        per = 1.0 / (ix['fps'] * 0.92) + 0.006
        kalan = butce.kalan() - 14
        cap = SEG_MAX if kalan == float('inf') else min(SEG_MAX, int(kalan / per))
        if cap < 45 or (did and cap < min(rem, 150)): break
        n = min(rem, cap)
        if rem - n < 90 and rem > n and n > 300: n = rem - 90
        seg = f"{TMP}/seg_{job['name']}.mp4"
        if sp['k'] == 'src':
            f0 = sp['f'] + off; yol, lf, son = konum(job, f0); n = min(n, son - f0)   # ardışık dosyalarda f0'ın dosyası ve dosyadaki karesi
            ss = max(0.0, (lf - 0.05) * FD / FN)   # yarım kare geri arama ilk kareyi çiftliyordu (cfr); 0,05 kare tam karedir
            cmd = ['ffmpeg', '-v', 'error', '-y', '-ss', '%.6f' % ss, '-i', yol, '-frames:v', str(n), '-an', '-sn', '-dn', '-map', '0:v:0'] + ENC(FN, THREADS) + [seg]
        else:
            f0 = -1
            cmd = siyah_cmd(job, n, seg)
        t1 = time.time()
        try:
            to = None if butce.kalan() == float('inf') else max(5, butce.kalan() - 6)
            r = subprocess.run(cmd, capture_output=True, timeout=to)
        except subprocess.TimeoutExpired:
            ix['fps'] = max(4.0, ix['fps'] * 0.7); I.save(ix, sizes, sync); msgs.append(f'zaman aşımı n={n}'); break
        te = time.time() - t1
        if r.returncode != 0: raise RuntimeError('ffmpeg hata: ' + r.stderr.decode()[-600:])
        ftyp, moov, tr = M.parse_file(seg); vt = [t for t in tr if t.handler == 'vide'][0]
        assert len(vt.sizes) == n, ('kare sayısı', len(vt.sizes), n)
        assert not vt.has_ctts and M.contiguous(vt) and all(d == DELTA for c, d in vt.stts) and vt.timescale == FN, 'beklenmeyen parça yapısı'
        av = _avcc_of(vt.stsd)
        if not os.path.exists(f'{SD}/avcc.bin'):
            open(f'{SD}/avcc.bin', 'wb').write(av); open(f'{SD}/ftyp.bin', 'wb').write(ftyp); open(f'{SD}/tmpl_moov.bin', 'wb').write(moov)
            ix['ftyp_len'] = len(ftyp)
        else:
            assert av == open(f'{SD}/avcc.bin', 'rb').read(), 'avcC farklı (kodlayıcı değişmiş)'
        exp = ix['ftyp_len'] + 16 + ix['data_bytes']
        if ix['nframes'] == 0:
            os.makedirs(os.path.dirname(job['out']), exist_ok=True)
            with open(job['out'], 'wb') as fo: fo.write(open(f'{SD}/ftyp.bin', 'rb').read() + struct.pack('>I4sQ', 1, b'mdat', 0))
        cur = os.path.getsize(job['out'])
        if cur > exp: os.truncate(job['out'], exp); msgs.append(f'kırpıldı {cur}->{exp}')
        elif cur < exp: raise RuntimeError(f'çıktı dosyası kısa {cur} < {exp}')
        nb = int(vt.sizes.sum())
        with open(job['out'], 'ab') as fo:
            M.copy_range(seg, int(vt.offsets[0]), nb, fo); fo.flush(); os.fsync(fo.fileno())
        sy = vt.sync if vt.sync is not None else np.arange(1, n + 1)
        sync = np.concatenate((sync, sy + ix['nframes'])); sizes = np.concatenate((sizes, vt.sizes))
        ix['pieces'].append([si, f0, n, nb]); ix['nframes'] += n; ix['data_bytes'] += nb
        if sp['k'] == 'src' and n >= 150: ix['fps'] = min(60.0, max(2.0, 0.5 * ix['fps'] + 0.5 * (n / te)))
        ix['pos'] = [si, off + n] if off + n < sp['n'] else [si + 1, 0]
        I.save(ix, sizes, sync); did += n
        os.remove(seg)
    return did


def yama(OLD, NEW, spans, butce, msgs):
    """yama4: yeni aralıklarla yeni çıktıyı eski parçaları kopyalayarak kurar. Dönen: True bittiyse."""
    oj = OLD.job(); oi, osz, osy = OLD.load(); odata = oi['ftyp_len'] + 16; oout = oj['out']
    FN, FD = oj['fn'], oj['fd']; TMP = tmp_klasoru()
    pcs = oi['pieces']; fofs = np.concatenate(([0], np.cumsum([p[2] for p in pcs]))); bofs = np.concatenate(([0], np.cumsum([p[3] for p in pcs])))
    reuse = {}
    for i, p in enumerate(pcs):
        if p[1] >= 0: reuse[p[1]] = dict(n=p[2], nb=p[3], fo=int(fofs[i]), bo=int(bofs[i]))
    S = NEW.SD; os.makedirs(S, exist_ok=True)
    if not NEW.var():
        for fn in ('ftyp.bin', 'avcc.bin', 'tmpl_moov.bin'): shutil.copyfile(f'{OLD.SD}/{fn}', f'{S}/{fn}')
        jyaz(f'{S}/job.json', dict(oj, spans=spans, out=oout + '.yeni.mp4'))
        NEW.save(dict(pos=[0, 0], pieces=[], nframes=0, data_bytes=0, ftyp_len=oi['ftyp_len'], fps=oi['fps'], done=False, kopya=0, cizim=0),
                 np.zeros(0, dtype=np.int64), np.zeros(0, dtype=np.int64))
        with open(oout + '.yeni.mp4', 'wb') as fo: fo.write(open(f'{S}/ftyp.bin', 'rb').read() + struct.pack('>I4sQ', 1, b'mdat', 0))
    job = NEW.job(); ix, sizes, sync = NEW.load(); out = job['out']
    exp = ix['ftyp_len'] + 16 + ix['data_bytes']
    if os.path.getsize(out) > exp: os.truncate(out, exp)
    assert os.path.getsize(out) == exp
    avcc = open(f'{S}/avcc.bin', 'rb').read(); spans = job['spans']
    while ix['pos'][0] < len(spans):
        si, off = ix['pos']; sp = spans[si]; rem = sp['n'] - off
        if sp['k'] == 'black':
            f = -1; r = None
        else:
            f = sp['f'] + off; r = reuse.get(f)
        if r and r['n'] <= rem:
            if not butce.yeter(20): break
            with open(out, 'ab') as fo:
                M.copy_range(oout, odata + r['bo'], r['nb'], fo); fo.flush(); os.fsync(fo.fileno())
            n = r['n']; sizes = np.concatenate((sizes, osz[r['fo']:r['fo'] + n]))
            sl = osy[(osy > r['fo']) & (osy <= r['fo'] + n)] - r['fo']
            sync = np.concatenate((sync, sl + ix['nframes'])); ix['pieces'].append([si, f, n, r['nb']]); ix['kopya'] += n
        else:
            if sp['k'] == 'src':
                nxt = [kk for kk, vv in reuse.items() if f < kk < sp['f'] + sp['n'] and kk + vv['n'] <= sp['f'] + sp['n']]
                limit = (min(nxt) - f) if nxt else rem
            else: limit = rem
            per = 1.0 / (ix['fps'] * 0.92) + 0.006; kalan = butce.kalan() - 12
            cap = SEG_MAX if kalan == float('inf') else min(SEG_MAX, int(kalan / per))
            if cap < 30: break
            n = min(limit, cap); seg = f"{TMP}/yama_{job['name']}.mp4"; t1 = time.time()
            if sp['k'] == 'src':
                yol, lf, son = konum(job, f); n = min(n, son - f)
                cmd = ['ffmpeg', '-v', 'error', '-y', '-ss', '%.6f' % ((lf - 0.05) * FD / FN), '-i', yol, '-frames:v', str(n), '-an', '-map', '0:v:0'] + ENC(FN, THREADS) + [seg]
            else:
                cmd = siyah_cmd(job, n, seg)
            to = None if butce.kalan() == float('inf') else max(5, butce.kalan() - 6)
            subprocess.run(cmd, check=True, capture_output=True, timeout=to)
            _f, _m, tr = M.parse_file(seg); vt = [t for t in tr if t.handler == 'vide'][0]
            assert len(vt.sizes) == n and _avcc_of(vt.stsd) == avcc and M.contiguous(vt) and not vt.has_ctts, 'yama parçası uyumsuz'
            with open(out, 'ab') as fo:
                M.copy_range(seg, int(vt.offsets[0]), int(vt.sizes.sum()), fo); fo.flush(); os.fsync(fo.fileno())
            sizes = np.concatenate((sizes, vt.sizes)); sy = vt.sync if vt.sync is not None else np.arange(1, n + 1)
            sync = np.concatenate((sync, sy + ix['nframes'])); ix['pieces'].append([si, f, n, int(vt.sizes.sum())]); ix['cizim'] += n
            if n >= 150: ix['fps'] = min(60.0, max(2.0, 0.5 * ix['fps'] + 0.5 * n / (time.time() - t1)))
            os.remove(seg)
        ix['nframes'] += n; ix['data_bytes'] += int(ix['pieces'][-1][3])
        ix['pos'] = [si, off + n] if off + n < sp['n'] else [si + 1, 0]
        NEW.save(ix, sizes, sync)
    tot = sum(s['n'] for s in spans)
    if ix['pos'][0] < len(spans):
        msgs.append(f"yama sürüyor: {ix['nframes']}/{tot} kare (kopya {ix['kopya']}, çizilen {ix['cizim']})"); return False
    assert ix['nframes'] == tot == len(sizes) and os.path.getsize(out) == ix['ftyp_len'] + 16 + ix['data_bytes']
    os.replace(out, oout); job['out'] = oout; jyaz(f'{S}/job.json', job)
    n = 1
    while os.path.exists(f'{OLD.SD}_eski{n}'): n += 1
    os.rename(OLD.SD, f'{OLD.SD}_eski{n}'); os.rename(S, OLD.SD)
    msgs.append(f"yama tamam: {tot} kare, kopyalanan {ix['kopya']}, çizilen {ix['cizim']}")
    return True


def _kenara(SD, ek):
    n = 1
    while os.path.exists(f'{SD}_{ek}{n}'): n += 1
    os.rename(SD, f'{SD}_{ek}{n}')


def girdiler(v):
    pp = v.i('eslem_parcali.json')                      # yalnız parçalı kamerası olan videoda (öbürlerinin parmağı değişmesin)
    return [v.k('kesim_aralik.json')] + [y for k in v.kameralar for y in k['yollar']] + ([pp] if os.path.exists(pp) else [])


def calis(v, butce):
    msgs = []; bitti = 0
    for kam in v.kameralar:
        SD = v.i(f"cizim_{kam['ad']}"); I = Is(SD); N = Is(SD + '_yeni')
        sp = spans_of(v, kam['ad'])
        if I.var() and I.job().get('ortam') != ortam() and not I.video_bitti():
            msgs.append(f"{kam['etiket']}: yarım iş başka ortamda başlamış, baştan çiziliyor"); _kenara(SD, 'iptal')
        if not I.var():
            kur(v, kam, SD)
        if I.job()['spans'] == sp:
            if not I.video_bitti():
                if not butce.yeter(60): msgs.append(f"{kam['etiket']}: süre kalmadı"); break
                did = ciz(I, butce, msgs)
                ix = joku(f'{SD}/idx.json'); tot = sum(s['n'] for s in sp)
                msgs.append(f"{kam['etiket']}: {ix['nframes']}/{tot} kare ({100 * ix['nframes'] / max(1, tot):.0f}%), {ix['fps']:.1f} kare/sn")
            if I.video_bitti(): bitti += 1
            continue
        # aralıklar değişmiş: yama ya da baştan
        ix0 = joku(f'{SD}/idx.json', {'nframes': 0})
        if ix0['nframes'] == 0 or I.job().get('ortam') != ortam():
            _kenara(SD, 'iptal'); kur(v, kam, SD); msgs.append(f"{kam['etiket']}: aralıklar değişti, baştan çiziliyor"); continue
        if N.var() and N.job()['spans'] != sp: _kenara(N.SD, 'iptal')
        if not butce.yeter(60): msgs.append(f"{kam['etiket']}: süre kalmadı"); break
        if yama(I, N, sp, butce, msgs) and Is(SD).video_bitti(): bitti += 1
    if bitti == len(v.kameralar): return 'tamam', '; '.join(msgs) or 'çizim tamam'
    return 'suruyor', '; '.join(msgs)
