# kamera.py: Berk şeridinin kamerası. «Editörün Kamera Dili», itme modu (29 Ekim); sayılar Kendini Eğit ilk 5 dk'nın
# berk_serit2.py'siyle birebir (aynı işlem sırası: aynı kare).
#   itme:        z = z0·(1 + itme·tanh(hiz·e/itme)),  e = t − g·(1 − e^(−t/g))   t: şeridin başından geçen süre (sn)
#                yaklaşık %0,4/sn, 10 sn'de ~%3, 40 sn'de ~%10, yumuşak tavan %12
#   anlık zoom:  kendi aralığında z × zoom (o anki itmenin üstüne; girişi ve çıkışı sert)
#   sabit nokta: kaynak karesinde (px, py) oranındaki nokta kadrajda yerinde kalır (yüz yerinde kalsın diye)
# Şerit kesimlerde sıfırlanmaz; tam ekrandan ve yan metinden sonra yeniden genişten başlar (s0 = şeridin ilk karesi).
# Yan metin kiti gibi Berk'in kadrajını devralan sahneler aynı işlevlerle o karedeki ölçeği ve konumu bulur.
import math

VARSAYILAN = {'z0': 1.0, 'px': 0.52, 'py': 0.37, 'zoom': 1.22, 'itme': 0.12, 'hiz': 0.004, 'gecikme': 1.5}


def ayar(k=None):
    """varsayılanların üstüne videonun kamera ayarı (birlestir_ayar.json → kamera)."""
    d = dict(VARSAYILAN)
    for a, b in (k or {}).items():
        if a in VARSAYILAN and b is not None: d[a] = float(b)
    return d


def itme(n, fps, k):
    """şeridin başından n kare sonra itmenin ölçeği."""
    t = n / fps
    e = t - k['gecikme'] * (1 - math.exp(-t / k['gecikme']))
    return k['z0'] * (1 + k['itme'] * math.tanh(k['hiz'] * e / k['itme']))


def olcek(f, s0, zoomlar, fps, k):
    """f karesinde ölçek: şerit s0'da başladı; zoomlar [[a, b), ...] çıkış kareleri."""
    z = itme(f - s0, fps, k)
    if any(a <= f < b for a, b in zoomlar):
        z *= k['zoom']
    return z


def kadraj(z, k, IW, IH):
    """kadrajın kaynak karesindeki sol üst köşesi (piksel): (x0, y0); görünen alan IW/z × IH/z."""
    return k['px'] * IW * (1 - 1 / z), k['py'] * IH * (1 - 1 / z)


def devir(f, s0, zoomlar, fps, k):
    """f karesinde kadraj, oranlarla: ölçek, görünen alanın sol üst köşesi (x0/IW, y0/IH); kadrajı devralan sahneler için."""
    z = olcek(f, s0, zoomlar, fps, k)
    return {'kare': f, 'olcek': round(z, 6), 'x0': round(k['px'] * (1 - 1 / z), 6), 'y0': round(k['py'] * (1 - 1 / z), 6)}
