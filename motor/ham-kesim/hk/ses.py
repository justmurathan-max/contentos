# ses.py: kameraların ses izini çıkarır. PCM sesi MP4'ün içinden yalnız ses parçalarını okuyarak alır (videoyu okumaz, 4K dosyada hızlı);
# PCM değilse ffmpeg'e düşer. Her kamera için 16 kHz mono (eşleme ve döküm), ses kaynağı kamerası için 48 kHz WAV (son ses) ve bilgi dosyası.
# 25 Kasım hattının ses_cikar.py'sinden alındı.
import os, struct, json, time, wave, subprocess, math, re
import numpy as np
from . import mp4lib as M
from .ortak import jyaz, joku, parmak, P


def video_bilgisi(src):
    r = subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries',
                        'stream=width,height,pix_fmt,color_range,color_space,color_transfer,color_primaries,r_frame_rate,nb_frames,codec_name',
                        '-of', 'json', src], capture_output=True, text=True)
    s = json.loads(r.stdout or '{}').get('streams', [{}])[0]
    return s


def _izler(src):
    tl = M.top_level(src); moov = None
    for typ, pos, hl, size in tl:
        if typ == 'moov': moov = M.read_box(src, pos, size)
    assert moov is not None, 'moov yok'
    bilgi = {'kaynak': src, 'izler': []}; ses = None
    for tp in M.find_all(moov, 'trak', 8, len(moov)):
        p, hl, sz = tp; b = moov[p:p + sz]
        hd = M.find_path(b, ['trak', 'mdia', 'hdlr']); handler = b[hd[0] + hd[1] + 8:hd[0] + hd[1] + 12].decode('latin1')
        md = M.find_path(b, ['trak', 'mdia', 'mdhd']); v = b[md[0] + md[1]]
        ts, dur = (struct.unpack('>IQ', b[md[0] + md[1] + 20:md[0] + md[1] + 32]) if v == 1 else struct.unpack('>II', b[md[0] + md[1] + 12:md[0] + md[1] + 20]))
        el = M.find_path(b, ['trak', 'edts', 'elst']); elst = None
        if el:
            q = el[0] + el[1]; ver = b[q]; n = struct.unpack('>I', b[q + 4:q + 8])[0]; elst = []
            for i in range(n):
                if ver == 1: segd, mt = struct.unpack('>Qq', b[q + 8 + 20 * i:q + 24 + 20 * i])
                else: segd, mt = struct.unpack('>Ii', b[q + 8 + 12 * i:q + 16 + 12 * i])
                elst.append([segd, mt])
        st = M.find_path(b, ['trak', 'mdia', 'minf', 'stbl']); kids = {t: (q, h, z) for t, q, h, z in M.iter_boxes(b, st[0] + st[1], st[0] + st[2])}
        q, h, z = kids['stsz']; ss, cnt = struct.unpack('>II', b[q + h + 4:q + h + 12])
        q, h, z = kids['stts']; n = struct.unpack('>I', b[q + h + 4:q + h + 8])[0]; stts = [list(struct.unpack('>II', b[q + h + 8 + 8 * i:q + h + 16 + 8 * i])) for i in range(min(n, 5))]
        iz = dict(tur=handler, timescale=ts, sure=dur / ts, ornek=cnt, ornek_boyu=ss, stts=stts, elst=elst)
        bilgi['izler'].append(iz)
        if handler == 'soun' and ses is None:
            sd = kids['stsd']; q = sd[0] + sd[1] + 8; fmt = b[q + 4:q + 8].decode('latin1')
            ch, bits = struct.unpack('>HH', b[q + 24:q + 28]); sr = struct.unpack('>I', b[q + 32:q + 36])[0] >> 16
            iz.update(fmt=fmt, kanal=ch, bit=bits, hz=sr)
            if fmt in ('twos', 'sowt') and bits == 16 and ss > 0:
                q, h, z = kids['stsc']; n = struct.unpack('>I', b[q + h + 4:q + h + 8])[0]; stsc = [struct.unpack('>III', b[q + h + 8 + 12 * i:q + h + 20 + 12 * i]) for i in range(n)]
                if 'stco' in kids:
                    q, h, z = kids['stco']; n = struct.unpack('>I', b[q + h + 4:q + h + 8])[0]; co = np.frombuffer(b[q + h + 8:q + h + 8 + 4 * n], dtype='>u4').astype(np.int64)
                else:
                    q, h, z = kids['co64']; n = struct.unpack('>I', b[q + h + 4:q + h + 8])[0]; co = np.frombuffer(b[q + h + 8:q + h + 8 + 8 * n], dtype='>u8').astype(np.int64)
                spc = np.zeros(len(co), dtype=np.int64)
                for i, (fc, n_, _d) in enumerate(stsc):
                    last = stsc[i + 1][0] - 1 if i + 1 < len(stsc) else len(co); spc[fc - 1:last] = n_
                ses = dict(fmt=fmt, ch=ch, bits=bits, sr=sr, co=co, nbyte=spc * ss, ss=ss, cnt=cnt)
                iz.update(parca=len(co))
            else:
                ses = dict(fmt=fmt, ch=ch, bits=bits, sr=sr, co=None)
    return bilgi, ses


def _pcm_oku(src, ses):
    sira = np.argsort(ses['co']); toplam = int(ses['nbyte'].sum()); buf = bytearray(toplam)
    acc = np.concatenate(([0], np.cumsum(ses['nbyte'])))
    with open(src, 'rb', buffering=0) as f:
        for i in sira:
            f.seek(int(ses['co'][i])); d = f.read(int(ses['nbyte'][i])); buf[acc[i]:acc[i] + len(d)] = d
    dt = '<i2' if ses['fmt'] == 'sowt' else '>i2'
    return np.frombuffer(bytes(buf), dtype=dt).astype('<i2').reshape(-1, ses['ch'])


def _ffmpeg_pcm(src, sr):
    """PCM olmayan ses (AAC vb.): ffmpeg ile 48 kHz 16 bit, kanallar korunur."""
    r = subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'a:0', '-show_entries', 'stream=channels', '-of', 'csv=p=0', src], capture_output=True, text=True)
    ch = int((r.stdout.strip() or '1').split(',')[0])
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', src, '-vn', '-map', '0:a:0', '-f', 's16le', '-acodec', 'pcm_s16le', '-ar', str(sr), '-'], capture_output=True, check=True).stdout
    return np.frombuffer(raw, dtype='<i2').reshape(-1, ch)


def _wav_yaz(p, x, sr):
    tmp = p + '.yazilir.wav'
    with wave.open(tmp, 'wb') as w:
        w.setnchannels(x.shape[1]); w.setsampwidth(2); w.setframerate(sr); w.writeframes(np.ascontiguousarray(x).tobytes())
    os.replace(tmp, p)


def _16k(x, sr, out16):
    """16 kHz mono; ffmpeg'in kendi aşağı karışımı ve yeniden örneklemesi (eski hatta 48 kHz WAV'dan üretilenle aynı)."""
    tmp = out16 + '.yazilir.wav'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 's16le', '-ar', str(sr), '-ac', str(x.shape[1]), '-i', '-', '-ac', '1', '-ar', '16000', tmp],
                   input=np.ascontiguousarray(x).tobytes(), check=True)
    os.replace(tmp, out16)


def ozet(x, sr):
    xs = x.astype(np.float32); ch = x.shape[1]
    return dict(kanal=ch, hz=sr, ornek=len(xs), sure=len(xs) / sr,
                kanal_rms_db=[float(20 * np.log10(np.sqrt(np.mean((xs[:, c] / 32768) ** 2)) + 1e-12)) for c in range(ch)],
                kanal_tepe=[int(np.abs(xs[:, c]).max()) for c in range(ch)])


def _oku(p):
    s_ = p['_ses']; return _pcm_oku(p['_src'], s_) if s_.get('co') is not None else _ffmpeg_pcm(p['_src'], 48000)


def kamera(v, kam):
    """Bir kameranın sesini çıkarır: ses_<kam>.json, ses_<kam>_16k.wav, ses kaynağıysa ses_<kam>.wav (48 kHz).
    Kamera birden çok ardışık dosyadaysa (2 Ara 2026) dosyalar tek zaman çizgisine dizilir: her dosyanın sesi kendi kare sayısına denk
    örneğe kırpılır ya da sessizlikle tamamlanır, dosya sınırlarında 20 ms yumuşatma yapılır; sınırlar bilgi dosyasında (video.parcalar)."""
    T0 = time.time(); ad = kam['ad']; yollar = kam.get('yollar') or [kam['yol']]
    for src in yollar:
        if not os.path.exists(src): raise FileNotFoundError(f'kaynak yok: {src}')
    parca = []; kare = 0; bilgi = None; uyari = []
    for src in yollar:                                   # 1. tur: izler ve kare sayıları (yalnız moov okunur)
        b_, s_ = _izler(src)
        vi = [i for i in b_['izler'] if i['tur'] == 'vide'][0]
        g = math.gcd(vi['timescale'], vi['stts'][0][1]); fn, fd = vi['timescale'] // g, vi['stts'][0][1] // g
        vb = video_bilgisi(src)
        if len(vi['stts']) > 1: uyari.append('görüntü izinde değişken kare süresi var' + (f' ({os.path.basename(src)})' if len(yollar) > 1 else ''))
        assert s_, 'ses izi yok'
        sr = s_['sr'] if s_.get('co') is not None else 48000
        if bilgi is None:
            bilgi = b_; sr0, ch0, fmt0 = sr, s_['ch'], s_['fmt']
            bilgi['video'] = dict(fn=fn, fd=fd, kare=0, genislik=int(vb.get('width', 3840)), yukseklik=int(vb.get('height', 2160)),
                                  pix_fmt=vb.get('pix_fmt'), renk_araligi=vb.get('color_range'), transfer=vb.get('color_transfer'), kodek=vb.get('codec_name'))
        else:
            V = bilgi['video']
            if (fn, fd) != (V['fn'], V['fd']): raise RuntimeError(f'{os.path.basename(src)}: kare hızı ilk dosyadan farklı ({fn}/{fd})')
            if (int(vb.get('width', 0)), int(vb.get('height', 0))) != (V['genislik'], V['yukseklik']): raise RuntimeError(f'{os.path.basename(src)}: çözünürlük ilk dosyadan farklı')
            if (sr, s_['ch']) != (sr0, ch0): raise RuntimeError(f'{os.path.basename(src)}: ses biçimi ilk dosyadan farklı')
        parca.append(dict(dosya=os.path.basename(src), ilk=kare, kare=vi['ornek'], _ses=s_, _src=src)); kare += vi['ornek']
    V = bilgi['video']; V['kare'] = kare; fn, fd = V['fn'], V['fd']; sr = sr0
    if uyari: bilgi['uyari'] = '; '.join(uyari)
    if len(parca) == 1:
        x = _oku(parca[0])
    else:                                                # 2. tur: sesler tek zaman çizgisine, dosya dosya
        boy = [P(p['ilk'] + p['kare'], sr, fn, fd) - P(p['ilk'], sr, fn, fd) for p in parca]
        x = np.zeros((sum(boy), ch0), dtype='<i2'); o = 0; FADE = int(round(0.02 * sr))
        ramp = (0.5 - 0.5 * np.cos(np.linspace(0, np.pi, FADE)))[:, None]
        for i, (p, L) in enumerate(zip(parca, boy)):
            xi = _oku(p)
            if xi.shape[1] != ch0: raise RuntimeError(f"{p['dosya']}: ses kanal sayısı ilk dosyadan farklı")
            m = min(L, len(xi)); x[o:o + m] = xi[:m]; p['ses_fark'] = int(len(xi) - L); del xi   # artı: kırpılan, eksi: sessizlikle tamamlanan örnek
            k_ = min(FADE, m)
            if i > 0: x[o:o + k_] = np.round(x[o:o + k_].astype(np.float32) * ramp[:k_]).astype('<i2')
            if i < len(parca) - 1: x[o + m - k_:o + m] = np.round(x[o + m - k_:o + m].astype(np.float32) * ramp[::-1][FADE - k_:]).astype('<i2')
            o += L
    for p in parca: p.pop('_ses', None); p.pop('_src', None)
    if len(parca) > 1: V['parcalar'] = parca; bilgi['kaynak'] = yollar
    bilgi['ses'] = ozet(x, sr); bilgi['ses']['fmt'] = fmt0
    if v.ses_kamera == ad: _wav_yaz(v.ses48(ad), x, sr)
    _16k(x, sr, v.ses16(ad))
    bilgi['sure_sn'] = round(time.time() - T0, 1); bilgi['parmak'] = parmak(*yollar)
    jyaz(v.ses_bilgi(ad), bilgi)
    ek = f", {len(parca)} dosya" if len(parca) > 1 else ''
    return f"{kam['etiket']}: {V['genislik']}x{V['yukseklik']} {fn}/{fd} kare/sn, {kare} kare{ek}, ses {sr} Hz {x.shape[1]} kanal, {bilgi['ses']['sure']:.1f} sn ({bilgi['sure_sn']:.0f} sn)"


def ayri(v):
    """Ayrı mikrofon kaydı: 16 kHz mono (eşleme için) ve 48 kHz bilgi."""
    src = v.ses_dosya
    tmp = v.ayri16() + '.yazilir.wav'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', src, '-ac', '1', '-ar', '16000', tmp], check=True); os.replace(tmp, v.ayri16())
    r = subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'stream=sample_rate,channels:format=duration', '-of', 'json', src], capture_output=True, text=True)
    jyaz(v.i('ayri_ses.json'), dict(kaynak=src, bilgi=json.loads(r.stdout or '{}'), parmak=parmak(src)))
    return 'ayrı ses: 16 kHz hazır'


def tepe_db(src):
    r = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', src, '-af', 'volumedetect', '-f', 'null', '-'], capture_output=True, text=True)
    m = re.findall(r'max_volume:\s*(-?[\d.]+) dB', r.stderr); return float(m[-1]) if m else None


def cikis_suzgec(kirp):
    """48 kHz kopyanın süzgeci: kayıt tam ölçeğe vurmuşsa (kırpılma) önce kendi hızında adeclip, sonra 48 kHz ve 6 dB pay (yeniden kurulan
    tepeler 16 bitte yeniden kırpılmasın; düzeyi birleştirme −14 LUFS'e getirir)."""
    return 'adeclip,aresample=48000,volume=-6dB' if kirp else 'aresample=48000'


def cikis(v):
    """çıkış sesi (5 Ara 2026): videonun sesi olacak ayrı kayıt; 16 kHz mono (eşleme) ve 48 kHz mono (kesilmiş ses)."""
    src = v.cikis_dosya; tepe = tepe_db(src); kirp = tepe is not None and tepe >= -0.1
    for af, hedef in (('aresample=16000', v.cikis16()), (cikis_suzgec(kirp), v.cikis48())):
        tmp = hedef + '.yazilir.wav'
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', src, '-ac', '1', '-af', af, '-c:a', 'pcm_s16le', tmp], check=True); os.replace(tmp, hedef)
    r = subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'stream=sample_rate,channels:format=duration', '-of', 'json', src], capture_output=True, text=True)
    jyaz(v.i('cikis_ses.json'), dict(kaynak=src, bilgi=json.loads(r.stdout or '{}'), parmak=parmak(src), tepe_db=tepe, kirpilma=kirp,
                                      suzgec48=cikis_suzgec(kirp)))
    return 'çıkış sesi: 16 ve 48 kHz hazır' + (f' (kayıt kırpılmış, tepe {tepe:+.1f} dB: adeclip ve 6 dB pay)' if kirp else '')


def girdiler(v):
    return ([y for k in v.kameralar for y in k['yollar']] + ([v.ses_dosya] if v.ses_dosya else []) + [dict(ses=v.ses_kamera, kanal=v.ses_kanal)]
            + ([v.cikis_dosya, 'cikis'] if v.cikis_dosya else []))


def calis(v, butce):
    msg = []
    for kam in v.kameralar:
        b = joku(v.ses_bilgi(kam['ad']))
        tamam = b and b.get('parmak') == parmak(*kam['yollar']) and os.path.exists(v.ses16(kam['ad'])) and (v.ses_kamera != kam['ad'] or os.path.exists(v.ses48(kam['ad'])))
        if tamam: continue
        gerek = 15 + 2.5 * sum(os.path.getsize(y) for y in kam['yollar'] if os.path.exists(y)) / 1e9
        if not butce.yeter(gerek): return 'suruyor', '; '.join(msg + ['süre kalmadı'])
        msg.append(kamera(v, kam))
    if v.ses_dosya:
        b = joku(v.i('ayri_ses.json'))
        if not (b and b.get('parmak') == parmak(v.ses_dosya) and os.path.exists(v.ayri16())):
            if not butce.yeter(60): return 'suruyor', '; '.join(msg + ['süre kalmadı'])
            msg.append(ayri(v))
    if v.cikis_dosya:
        b = joku(v.i('cikis_ses.json'))
        if not (b and b.get('parmak') == parmak(v.cikis_dosya) and 'suzgec48' in b and os.path.exists(v.cikis16()) and os.path.exists(v.cikis48())):
            if not butce.yeter(60): return 'suruyor', '; '.join(msg + ['süre kalmadı'])
            msg.append(cikis(v))
    return 'tamam', '; '.join(msg) or 'sesler zaten çıkarılmış'
