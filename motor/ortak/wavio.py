# wavio.py: 16 bit PCM WAV okuma. Python 3.9'un wave modülü ffmpeg'in yazdığı WAVE_FORMAT_EXTENSIBLE başlığını okuyamıyor; bu okur.
import struct
import numpy as np


class Wav:
    def __init__(self, p):
        self.p = p
        with open(p, 'rb') as f:
            h = f.read(12)
            if h[:4] not in (b'RIFF', b'RF64') or h[8:12] != b'WAVE': raise ValueError(f'WAV değil: {p}')
            self.fmt = None; self.ofs = None; self.size = None
            while True:
                c = f.read(8)
                if len(c) < 8: break
                cid, sz = c[:4], struct.unpack('<I', c[4:])[0]
                if cid == b'fmt ':
                    d = f.read(sz); tag, ch, sr, _br, _ba, bits = struct.unpack('<HHIIHH', d[:16])
                    if tag == 0xFFFE and len(d) >= 26: tag = struct.unpack('<H', d[24:26])[0]
                    if tag != 1 or bits != 16: raise ValueError(f'yalnız 16 bit PCM okunur: {p} (biçim {tag}, {bits} bit)')
                    self.ch, self.sr = ch, sr
                    if sz % 2: f.read(1)
                elif cid == b'data':
                    self.ofs = f.tell(); self.size = sz
                    if sz == 0xFFFFFFFF or sz == 0:   # akış olarak yazılmış: dosya sonuna kadar
                        f.seek(0, 2); self.size = f.tell() - self.ofs
                    break
                else:
                    f.seek(sz + (sz % 2), 1)
        if self.ofs is None: raise ValueError(f'data bölümü yok: {p}')
        self.n = self.size // (2 * self.ch)

    def oku(self, bas=0, say=None):
        """örnekler (n, kanal) int16."""
        say = self.n - bas if say is None else max(0, min(say, self.n - bas))
        with open(self.p, 'rb') as f:
            f.seek(self.ofs + bas * 2 * self.ch); b = f.read(say * 2 * self.ch)
        return np.frombuffer(b, dtype='<i2').reshape(-1, self.ch)


def oku_mono_f32(p):
    """mono ya da ilk kanal, float32 (-1..1)."""
    w = Wav(p); x = w.oku()
    return (x[:, 0] if x.shape[1] == 1 else x.mean(1)).astype(np.float32) / 32768, w.sr
