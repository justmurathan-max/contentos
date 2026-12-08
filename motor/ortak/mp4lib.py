import struct, os
import numpy as np

CONTAINERS = {'moov','trak','mdia','minf','stbl','edts','dinf','udta'}

def iter_boxes(buf, start=0, end=None):
    end = len(buf) if end is None else end
    p = start
    while p + 8 <= end:
        size, typ = struct.unpack('>I4s', buf[p:p+8]); hl = 8
        if size == 1:
            size = struct.unpack('>Q', buf[p+8:p+16])[0]; hl = 16
        elif size == 0:
            size = end - p
        if size < hl: raise ValueError('bozuk kutu %r @%d' % (typ, p))
        yield typ.decode('latin1'), p, hl, size
        p += size

def find_all(buf, typ, start=0, end=None):
    return [(p, hl, sz) for t, p, hl, sz in iter_boxes(buf, start, end) if t == typ]

def find_path(buf, path, start=0, end=None):
    """ilk eşleşen kutunun (p, hl, size) değeri; yoksa None"""
    cur = (start, 0, (len(buf) if end is None else end) - start)
    s, e = start, (len(buf) if end is None else end)
    for typ in path:
        hit = None
        for t, p, hl, sz in iter_boxes(buf, s, e):
            if t == typ: hit = (p, hl, sz); break
        if hit is None: return None
        cur = hit; s = hit[0] + hit[1]; e = hit[0] + hit[2]
    return cur

def box(typ, payload):
    return struct.pack('>I4s', 8 + len(payload), typ.encode('latin1')) + payload

def top_level(path):
    """dosyadaki üst düzey kutular: [(typ, pos, hl, size)] (dosyayı belleğe almadan)"""
    out = []; fsz = os.path.getsize(path)
    with open(path, 'rb') as f:
        p = 0
        while p + 8 <= fsz:
            f.seek(p); h = f.read(16)
            size, typ = struct.unpack('>I4s', h[:8]); hl = 8
            if size == 1: size = struct.unpack('>Q', h[8:16])[0]; hl = 16
            elif size == 0: size = fsz - p
            out.append((typ.decode('latin1'), p, hl, size)); p += size
    return out

def read_box(path, pos, size):
    with open(path, 'rb') as f:
        f.seek(pos); return f.read(size)

class Track:
    pass

def parse_trak(moov, tp):
    """moov baytları içindeki bir trak kutusunu çözer (tp = (p,hl,size))"""
    t = Track(); p, hl, sz = tp
    t.raw = moov[p:p+sz]
    b = t.raw
    hd = find_path(b, ['trak','mdia','hdlr']); t.handler = b[hd[0]+hd[1]+8:hd[0]+hd[1]+12].decode('latin1')
    md = find_path(b, ['trak','mdia','mdhd']); v = b[md[0]+md[1]]
    if v == 1: t.timescale, t.duration = struct.unpack('>IQ', b[md[0]+md[1]+20:md[0]+md[1]+32])
    else: t.timescale, t.duration = struct.unpack('>II', b[md[0]+md[1]+12:md[0]+md[1]+20])
    st = find_path(b, ['trak','mdia','minf','stbl']); s0, s1 = st[0]+st[1], st[0]+st[2]
    kids = {typ: (q, h, z) for typ, q, h, z in iter_boxes(b, s0, s1)}
    t.stbl_kids = kids
    q, h, z = kids['stsd']; t.stsd = b[q:q+z]
    q, h, z = kids['stts']; n = struct.unpack('>I', b[q+h+4:q+h+8])[0]
    t.stts = [struct.unpack('>II', b[q+h+8+8*i:q+h+16+8*i]) for i in range(n)]
    q, h, z = kids['stsz']; ss, cnt = struct.unpack('>II', b[q+h+4:q+h+12])
    t.sizes = np.full(cnt, ss, dtype=np.int64) if ss else np.frombuffer(b[q+h+12:q+h+12+4*cnt], dtype='>u4').astype(np.int64)
    q, h, z = kids['stsc']; n = struct.unpack('>I', b[q+h+4:q+h+8])[0]
    t.stsc = [struct.unpack('>III', b[q+h+8+12*i:q+h+20+12*i]) for i in range(n)]
    if 'stco' in kids:
        q, h, z = kids['stco']; n = struct.unpack('>I', b[q+h+4:q+h+8])[0]
        t.chunk_off = np.frombuffer(b[q+h+8:q+h+8+4*n], dtype='>u4').astype(np.int64)
    else:
        q, h, z = kids['co64']; n = struct.unpack('>I', b[q+h+4:q+h+8])[0]
        t.chunk_off = np.frombuffer(b[q+h+8:q+h+8+8*n], dtype='>u8').astype(np.int64)
    if 'stss' in kids:
        q, h, z = kids['stss']; n = struct.unpack('>I', b[q+h+4:q+h+8])[0]
        t.sync = np.frombuffer(b[q+h+8:q+h+8+4*n], dtype='>u4').astype(np.int64)  # 1 tabanlı
    else:
        t.sync = None
    t.has_ctts = 'ctts' in kids
    # örnek başına ofset
    nch = len(t.chunk_off); spc = np.zeros(nch, dtype=np.int64)
    for i, (fc, n_, _d) in enumerate(t.stsc):
        last = t.stsc[i+1][0] - 1 if i + 1 < len(t.stsc) else nch
        spc[fc-1:last] = n_
    assert spc.sum() == len(t.sizes), (spc.sum(), len(t.sizes))
    t.spc = spc
    off = np.zeros(len(t.sizes), dtype=np.int64); k = 0
    for c in range(nch):
        n_ = int(spc[c]); 
        if n_ == 0: continue
        cs = np.concatenate(([0], np.cumsum(t.sizes[k:k+n_])[:-1]))
        off[k:k+n_] = t.chunk_off[c] + cs; k += n_
    t.offsets = off
    return t

def parse_file(path):
    """(ftyp_bytes, moov_bytes, [Track...])"""
    tl = top_level(path); ftyp = moov = None
    for typ, pos, hl, size in tl:
        if typ == 'ftyp': ftyp = read_box(path, pos, size)
        if typ == 'moov': moov = read_box(path, pos, size)
    assert moov is not None, 'moov yok'
    m0 = 8
    tracks = [parse_trak(moov, tp) for tp in find_all(moov, 'trak', m0, len(moov))]
    return ftyp, moov, tracks

def contiguous(t):
    o, s = t.offsets, t.sizes
    return bool(np.all(o[1:] == o[:-1] + s[:-1]))

def copy_range(src, pos, n, fout, bufsize=8 << 20):
    with open(src, 'rb') as f:
        f.seek(pos); left = n
        while left > 0:
            b = f.read(min(bufsize, left))
            if not b: raise IOError('erken dosya sonu')
            fout.write(b); left -= len(b)

def full(typ, payload, version=0, flags=0):
    return box(typ, struct.pack('>I', (version << 24) | flags) + payload)

def rle_stsc(spc):
    out = []; prev = None
    for i, n in enumerate(spc):
        if n != prev: out.append((i + 1, int(n), 1)); prev = n
    return out

def set_duration_tkhd(tkhd, dur_movie, track_id=None):
    b = bytearray(tkhd); hl = 8; v = b[hl]
    if v == 1:
        if track_id is not None: b[hl+20:hl+24] = struct.pack('>I', track_id)
        b[hl+28:hl+36] = struct.pack('>Q', dur_movie)
    else:
        if track_id is not None: b[hl+12:hl+16] = struct.pack('>I', track_id)
        b[hl+20:hl+24] = struct.pack('>I', dur_movie)
    return bytes(b)

def set_duration_mdhd(mdhd, dur_media):
    b = bytearray(mdhd); hl = 8; v = b[hl]
    if v == 1: b[hl+24:hl+32] = struct.pack('>Q', dur_media)
    else: b[hl+16:hl+20] = struct.pack('>I', dur_media)
    return bytes(b)

def set_mvhd(mvhd, dur_movie, next_id):
    b = bytearray(mvhd); hl = 8; v = b[hl]
    if v == 1: b[hl+24:hl+32] = struct.pack('>Q', dur_movie)
    else: b[hl+16:hl+20] = struct.pack('>I', dur_movie)
    b[-4:] = struct.pack('>I', next_id)
    return bytes(b)

def sub(buf, path):
    r = find_path(buf, path); 
    return None if r is None else buf[r[0]:r[0]+r[2]]

def build_video_trak(tmpl_trak, sizes, sync, piece_frames, data_start, delta, movie_ts, chunk_len=25):
    """tmpl_trak: ilk parçanın trak baytları. sizes: tüm örnek boyutları. sync: 1 tabanlı senkron örnek no'ları.
    piece_frames: eklenen her parçanın kare sayısı (parçalar dosyada ardışık). data_start: ilk örneğin dosya ofseti."""
    N = len(sizes); ts = struct.unpack('>I', sub(tmpl_trak, ['trak','mdia','mdhd'])[8+12:8+16])[0]
    offs = data_start + np.concatenate(([0], np.cumsum(sizes)[:-1]))
    spc = []; first = []
    k = 0
    for n in piece_frames:
        a = 0
        while a < n:
            m = min(chunk_len, n - a); spc.append(m); first.append(k + a); a += m
        k += n
    assert k == N
    co = offs[np.array(first, dtype=np.int64)]
    stts = full('stts', struct.pack('>III', 1, N, delta))
    stss = full('stss', struct.pack('>I', len(sync)) + np.asarray(sync, dtype='>u4').tobytes())
    r = rle_stsc(spc)
    stsc = full('stsc', struct.pack('>I', len(r)) + b''.join(struct.pack('>III', *x) for x in r))
    stsz = full('stsz', struct.pack('>II', 0, N) + np.asarray(sizes, dtype='>u4').tobytes())
    co64 = full('co64', struct.pack('>I', len(co)) + np.asarray(co, dtype='>u8').tobytes())
    stbl = box('stbl', sub(tmpl_trak, ['trak','mdia','minf','stbl','stsd']) + stts + stss + stsc + stsz + co64)
    minf_kids = b''
    for typ in ('vmhd', 'dinf'):
        minf_kids += sub(tmpl_trak, ['trak','mdia','minf', typ])
    minf = box('minf', minf_kids + stbl)
    dur_media = N * delta
    mdia = box('mdia', set_duration_mdhd(sub(tmpl_trak, ['trak','mdia','mdhd']), dur_media) + sub(tmpl_trak, ['trak','mdia','hdlr']) + minf)
    dur_movie = int(round(dur_media * movie_ts / ts))
    tkhd = set_duration_tkhd(sub(tmpl_trak, ['trak','tkhd']), dur_movie, 1)
    return box('trak', tkhd + mdia), dur_movie

def build_audio_trak(a, new_base, movie_ts, chunk_len=43):
    """a: m4a'dan çözülen Track. Ses verisi dosyada new_base'e, m4a'daki sırayla ve bitişik eklenmiş olmalı."""
    b = a.raw; kids = a.stbl_kids
    def kid(t):
        q, h, z = kids[t]; return b[q:q+z]
    N = len(a.sizes); offs = new_base + np.concatenate(([0], np.cumsum(a.sizes)[:-1]))
    first = np.arange(0, N, chunk_len); spc = [min(chunk_len, N - f) for f in first]
    co = offs[first]
    r = rle_stsc(spc)
    stsc = full('stsc', struct.pack('>I', len(r)) + b''.join(struct.pack('>III', *x) for x in r))
    co64 = full('co64', struct.pack('>I', len(co)) + np.asarray(co, dtype='>u8').tobytes())
    stbl = box('stbl', kid('stsd') + kid('stts') + stsc + kid('stsz') + co64 + b''.join(kid(t) for t in ('sgpd', 'sbgp') if t in kids))
    minf = box('minf', sub(b, ['trak','mdia','minf','smhd']) + sub(b, ['trak','mdia','minf','dinf']) + stbl)
    mdia = box('mdia', sub(b, ['trak','mdia','mdhd']) + sub(b, ['trak','mdia','hdlr']) + minf)
    tk = sub(b, ['trak','tkhd']); hl = 8; v = tk[hl]
    dur_movie = struct.unpack('>Q', tk[hl+28:hl+36])[0] if v == 1 else struct.unpack('>I', tk[hl+20:hl+24])[0]
    tkhd = set_duration_tkhd(tk, dur_movie, 2)
    edts = sub(b, ['trak','edts']) or b''
    return box('trak', tkhd + edts + mdia), dur_movie
