# ortak.py: ContentOS motorlarının ortak parçaları (motor/ortak). Video ayarı (ham.json), yolların bu ortamda bulunması (Mac'in kendisi, Mac VM'i, bulut),
# aşama kaydı ve parmak izi, süre bütçesi, günlük satırı, ffmpeg yardımcıları.
import os, sys, json, time, hashlib, platform, unicodedata, datetime, subprocess, math

MAC = platform.system() == 'Darwin'
MOTOR_KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # .../ContentOS/motor
CONTENTOS = os.environ.get('HK_CONTENTOS') or os.path.dirname(MOTOR_KOK)     # .../ContentOS (deneme için HK_CONTENTOS)
VIDEOLAR = os.path.join(CONTENTOS, 'videolar')
MODEL = 'mobiuslabsgmbh/faster-whisper-large-v3-turbo'
HOTWORDS = 'FounderOS, Claude, Cowork, ChatGPT, WhatsApp, CRM, yapay zeka'
if MAC:
    os.environ['PATH'] = '/opt/homebrew/bin:/usr/local/bin:' + os.environ.get('PATH', '')


def nfc(s): return unicodedata.normalize('NFC', s)
TR = datetime.timezone(datetime.timedelta(hours=3))   # Türkiye saati (yaz saati yok); Mac VM'i UTC'de çalışıyor
def simdi(): return datetime.datetime.now(TR).strftime('%Y-%m-%d %H:%M')
def bugun(): return datetime.datetime.now(TR).date().isoformat()
def fmt(t): return f"{int(t // 60):02d}:{t % 60:05.2f}"


def yol_coz(p):
    """Mac'teki tam yolu bu ortamda bulur: önce olduğu gibi, sonra Mac VM'inde $HOME/mnt/<bağlı klasör> altında."""
    if not p: return p
    p = os.path.expanduser(p)
    if os.path.exists(p): return p
    mnt = os.path.expanduser('~/mnt')
    if os.path.isdir(mnt):
        parca = [x for x in p.split('/')]
        for ad in sorted(os.listdir(mnt), key=len, reverse=True):
            parc_ad = ad.split('--')          # bağlı klasör adı «Untitled 1--sunum» gibi birden çok yol parçasından olabilir (/Volumes/Untitled 1/sunum)
            n = len(parc_ad)
            for i in range(len(parca) - n, -1, -1):
                if all(nfc(parca[i + j]) == nfc(parc_ad[j]) for j in range(n)):
                    q = os.path.join(mnt, ad, *parca[i + n:])
                    if os.path.exists(q): return q
    return p


def bul_nfc(p):
    """Dosya adında NFC/NFD farkı varsa klasördeki gerçek adı bulur."""
    if os.path.exists(p): return p
    d, b = os.path.dirname(p), nfc(os.path.basename(p))
    if os.path.isdir(d):
        for f in os.listdir(d):
            if nfc(f) == b or nfc(f).strip() == b.strip(): return os.path.join(d, f)
    return p


def tmp_klasoru():
    d = os.path.expanduser('~/Library/Caches/ContentOS/ham-kesim' if MAC else '~/hk_tmp')
    os.makedirs(d, exist_ok=True); return d


class Butce:
    """Mac VM'inde her çağrı en çok 180 sn sürer: işler bütçeyle çalışır, kaldığı yerden sürer. Bütçe yoksa sınırsız."""
    def __init__(self, sure=None): self.t0 = time.time(); self.sure = sure
    def gecen(self): return time.time() - self.t0
    def kalan(self): return math.inf if self.sure is None else self.sure - self.gecen()
    def yeter(self, sn): return self.kalan() >= sn
    def sinirli(self): return self.sure is not None


def joku(p, varsayilan=None):
    if not os.path.exists(p): return varsayilan
    with open(p) as f: return json.load(f)


def jyaz(p, d, girinti=1):
    tmp = p + '.yazilir'
    with open(tmp, 'w') as f: json.dump(d, f, ensure_ascii=False, indent=girinti)
    os.replace(tmp, p)


def parmak(*yollar):
    """Girdilerin parmak izi: küçük dosyada içerik özeti, büyük dosyada boyut ve baştan, sondan birer MB."""
    h = hashlib.sha1()
    for p in yollar:
        if p is None: h.update(b'-'); continue
        if isinstance(p, (dict, list)): h.update(json.dumps(p, sort_keys=True, ensure_ascii=False).encode()); continue
        if not os.path.exists(p): h.update(b'yok:' + os.path.basename(p).encode()); continue
        st = os.stat(p)
        with open(p, 'rb') as f:
            if st.st_size < 8_000_000: h.update(f.read())
            else:   # büyük dosya: boyut, baştan ve sondan 1 MB (kopyalanınca değişmez)
                h.update(str(st.st_size).encode()); h.update(f.read(1 << 20)); f.seek(-(1 << 20), 2); h.update(f.read(1 << 20))
    return h.hexdigest()[:16]


def ffmpeg_surum():
    try:
        s = subprocess.run(['ffmpeg', '-version'], capture_output=True, text=True).stdout.split()[2]
        return tuple(int(x) for x in s.split('-')[0].split('.')[:2] if x.isdigit())
    except Exception: return (0, 0)


def vsync0():
    """Kare kare çözümde zaman damgasına dokunmayan bayrak (ffmpeg 5.1 ve sonrası -fps_mode)."""
    return ['-fps_mode', 'passthrough'] if ffmpeg_surum() >= (5, 1) else ['-vsync', '0']


def P(F, sr, fn, fd):
    """F. karenin başındaki ses örneği: round(F * sr * fd / fn), yarım yukarı (eski hattaki (F*16016+5)//10 ile aynı)."""
    return (2 * F * sr * fd + fn) // (2 * fn)


class Video:
    """Bir videonun ham kesim ayarı ve yolları. Ayar: videolar/<id>/ham.json."""
    def __init__(self, vid):
        self.id = vid
        self.klasor = os.path.join(VIDEOLAR, vid)
        self.kurgu = os.path.join(self.klasor, 'kurgu')
        self.is_ = os.path.join(self.kurgu, 'ham_is')
        self.ayar_yolu = os.path.join(self.klasor, 'ham.json')
        a = joku(self.ayar_yolu)
        if a is None: raise FileNotFoundError(f'{vid}: ham.json yok')
        os.makedirs(self.is_, exist_ok=True)
        self.ayar = a
        self.kaynak_klasor = yol_coz(a['kaynak_klasor'])
        self.kameralar = []
        for k in a['kameralar']:
            d = dict(k); d.setdefault('etiket', k['ad'])
            # kamera birden çok ardışık dosyadaysa (her kayıtta yeni dosya açan kamera) «dosya» liste olur; dosyalar ad sırasıyla
            # tek zaman çizgisidir, ham kesim motoru onları tek kayıt gibi işler (2 Ara 2026). «yol» ilk dosya, «yollar» hepsi.
            d['yollar'] = [self.kaynak(x) for x in (k['dosya'] if isinstance(k['dosya'], list) else [k['dosya']])]
            d['yol'] = d['yollar'][0]; self.kameralar.append(d)
        ana = [k for k in self.kameralar if k.get('ana')]
        self.ana = ana[0] if ana else self.kameralar[0]
        s = a.get('ses') or {}
        self.ses_dosya = self.kaynak(s['dosya']) if s.get('dosya') else None      # ayrı mikrofon kaydı
        self.ses_kamera = None if self.ses_dosya else (s.get('kamera') or self.ana['ad'])
        self.ses_kanal = int(s.get('kanal', 0))
        # çıkış sesi (5 Ara 2026): yalnız videonun sesi bu ayrı kayıttan (ör. Rode); kesim, döküm ve eşleme kameranın sesiyle kalır
        self.cikis_dosya = self.kaynak(s['cikis']) if s.get('cikis') else None
        self.cikti_klasor = yol_coz(a.get('cikti_klasor') or a['kaynak_klasor'])
        self.cikti_ad = a.get('cikti_ad') or nfc(os.path.basename(a['kaynak_klasor'].rstrip('/'))).strip()
        self.hotwords = a.get('hotwords', HOTWORDS)

    def kaynak(self, ad):
        p = ad if os.path.isabs(ad) else os.path.join(self.kaynak_klasor, ad)
        return bul_nfc(yol_coz(p))

    def kaydet_ayar(self):
        jyaz(self.ayar_yolu, self.ayar)

    def k(self, ad): return os.path.join(self.kurgu, ad)
    def i(self, ad): return os.path.join(self.is_, ad)
    def kam(self, ad): return next(k for k in self.kameralar if k['ad'] == ad)
    def digerleri(self): return [k for k in self.kameralar if k['ad'] != self.ana['ad']]

    # ses dosyaları
    def ses16(self, kam): return self.k(f'ses_{kam}_16k.wav')
    def ses48(self, kam): return self.k(f'ses_{kam}.wav')
    def ses_bilgi(self, kam): return self.k(f'ses_{kam}.json')
    def ayri16(self): return self.i('ayri_ses_16k.wav')
    def cikis16(self): return self.i('cikis_ses_16k.wav')
    def cikis48(self): return self.i('cikis_ses_48k.wav')
    def zaman16(self):
        """kelime dökümü ve enerjinin sesi: ana kameranın zamanında 16 kHz."""
        if self.ses_dosya: return self.i('ayri_ses_hizali_16k.wav')
        return self.ses16(self.ses_kamera)

    def kare_bilgisi(self, kam):
        """(fn, fd, kare sayısı, genişlik, yükseklik) ses çıkarma aşamasının kaydından."""
        b = joku(self.ses_bilgi(kam))
        if not b: raise RuntimeError(f'{self.id}: {kam} kamerasının bilgisi yok (ses aşaması)')
        v = b['video']; return v['fn'], v['fd'], v['kare'], v['genislik'], v['yukseklik']

    def eslem(self):
        return joku(self.i('eslem.json'), {})

    def script_yolu(self):
        s = self.ayar.get('script')
        if s:
            p = self.kaynak(s) if not os.path.exists(self.k(s)) else self.k(s)
            return p if os.path.exists(p) else None
        for ad in ('script.txt', 'script.md'):
            if os.path.exists(self.k(ad)): return self.k(ad)
        return None

    def cikti(self, kam_etiket): return os.path.join(self.cikti_klasor, f'{self.cikti_ad} {kam_etiket} - kesilmiş.mp4')
    def cikti_ses(self): return os.path.join(self.cikti_klasor, f'{self.cikti_ad} - kesilmiş ses.wav')

    # aşama kaydı
    def asamalar(self): return joku(self.i('asamalar.json'), {})
    def asama_yaz(self, ad, kayit):
        d = self.asamalar(); d[ad] = kayit; jyaz(self.i('asamalar.json'), d)

    def gunluk(self, satir):
        with open(self.i('motor_gunlugu.txt'), 'a') as f: f.write(f'{simdi()} {satir}\n')


def videolar_sirada():
    """ham.json'unda "sira": true olan videolar, ad sırasıyla."""
    out = []
    if not os.path.isdir(VIDEOLAR): return out
    for vid in sorted(os.listdir(VIDEOLAR)):
        a = joku(os.path.join(VIDEOLAR, vid, 'ham.json'))
        if a and a.get('sira', True): out.append(vid)
    return out
