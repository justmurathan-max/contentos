#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ContentOS akış panosu (Claude'daki sayfa) için görüntü ve veri üretir.

Kayıtları ve pano verisini değiştirmez; yazdığı her şey bu klasörde (pano/bant) kalır.
Pano verisini (../pano-veri.js) okur; ondan önce `python3 ../pano-arac.py guncelle` çalışmış olmalı.

  python3 bant-arac.py guncelle              eksik kare, afiş ve izleme kopyalarını üretir; bant-veri.js ve paket.tar yazar
  python3 bant-arac.py guncelle --videosuz   izleme kopyası üretmez (hızlı)
  python3 bant-arac.py guncelle --sure 150   en çok 150 saniye çalışır; biten izleme kopyaları kalır, "kalan" 0 olana kadar yeniden çalıştırılır
  python3 bant-arac.py varlik URL ADRES      yüklenen izleme kopyasının sayfadaki adresini kaydeder
  python3 bant-arac.py surum

Dosyalar:
  k/            kareler (k/<kimlik>.jpg), video afişleri (k/p_<kimlik>.jpg), durak kareleri (k/d_<video>_<durak>.jpg)
  v/            izleme kopyaları (v/<kimlik>.mp4), 19 MB altında
  bant-veri.js  sayfanın okuduğu eşleme: pano verisindeki dosya adresi -> buradaki küçük dosya
  paket.tar     pano-veri.js + bant-veri.js + k/ ; buluta tek dosya olarak alınır
  bant-ayar.json   durak karelerinin elle seçimi
  bant-varlik.json yüklenmiş izleme kopyalarının adresleri
  bant-durum.json  hangi çıktı hangi kaynaktan üretildi (yeniden üretmemek için)
"""
import concurrent.futures
import hashlib
import json
import os
import subprocess
import sys
import tarfile
import time
import urllib.parse

ARAC_SURUMU = "0.2.1"
BURASI = os.path.dirname(os.path.abspath(__file__))
PANO = os.path.dirname(BURASI)
VERI_DOSYASI = os.path.join(PANO, "pano-veri.js")
AYAR_DOSYASI = os.path.join(BURASI, "bant-ayar.json")
VARLIK_DOSYASI = os.path.join(BURASI, "bant-varlik.json")
DURUM_DOSYASI = os.path.join(BURASI, "bant-durum.json")
CIKTI = os.path.join(BURASI, "bant-veri.js")
PAKET = os.path.join(BURASI, "paket.tar")
DURAKLAR = ["kesim", "harita", "kareler", "onizleme", "video", "yayin"]
VIDEO_UST_SINIR = 19.0e6  # sayfaya yüklenebilen dosya sınırı 20 MiB
UZUN = 300  # saniye; daha uzun videonun izleme kopyası üretilmez
VIDEO_UZANTI = (".mp4", ".mov", ".m4v", ".webm", ".mkv")


def oku_json(yol_, yoksa):
    try:
        with open(yol_, encoding="utf-8") as f:
            return json.load(f)
    except Exception:
        return yoksa


def yaz_json(yol_, veri):
    with open(yol_, "w", encoding="utf-8") as f:
        json.dump(veri, f, ensure_ascii=False, indent=1)


def pano_verisi():
    with open(VERI_DOSYASI, encoding="utf-8") as f:
        t = f.read()
    return json.loads(t[t.index("{"): t.rindex("}") + 1])


def yol(url):
    return os.path.normpath(os.path.join(PANO, urllib.parse.unquote(url)))


def kimlik(url):
    return hashlib.sha1(url.encode("utf-8")).hexdigest()[:12]


def ff(*arg, zaman=170):
    try:
        r = subprocess.run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", *arg],
                           capture_output=True, text=True, timeout=zaman)
        return r.returncode == 0, r.stderr.strip()[-300:]
    except subprocess.TimeoutExpired:
        return False, "zaman aşımı"
    except Exception as e:  # ffmpeg yok vb.
        return False, str(e)


def probe(dosya):
    try:
        r = subprocess.run(["ffprobe", "-v", "error", "-show_entries",
                            "stream=codec_type,codec_name,width,height:format=duration", "-of", "json", dosya],
                           capture_output=True, text=True, timeout=60)
        j = json.loads(r.stdout)
        b = {"v": None, "a": None, "w": 0, "h": 0, "sure": float(j.get("format", {}).get("duration") or 0)}
        for s in j.get("streams", []):
            if s.get("codec_type") == "video" and not b["v"]:
                b["v"], b["w"], b["h"] = s.get("codec_name"), int(s.get("width") or 0), int(s.get("height") or 0)
            if s.get("codec_type") == "audio" and not b["a"]:
                b["a"] = s.get("codec_name")
        return b
    except Exception:
        return {"v": None, "a": None, "w": 0, "h": 0, "sure": 0}


class Durum:
    """Hangi çıktının hangi kaynaktan (ve hangi andan) üretildiğini tutar."""

    def __init__(self):
        self.d = oku_json(DURUM_DOSYASI, {})

    def imza(self, kaynak, ek=None):
        return [os.path.relpath(kaynak, PANO), int(os.path.getmtime(kaynak)), ek]

    def taze(self, rel, kaynak, ek=None):
        hedef = os.path.join(BURASI, rel)
        return (self.d.get(rel) == self.imza(kaynak, ek) and os.path.exists(hedef) and os.path.getsize(hedef) > 0)

    def isaretle(self, rel, kaynak, ek=None):
        self.d[rel] = self.imza(kaynak, ek)

    def yaz(self):
        yaz_json(DURUM_DOSYASI, self.d)


def resim_uret(kaynak, hedef, tur, t):
    video = kaynak.lower().endswith(VIDEO_UZANTI)
    on = ["-ss", "%.2f" % (t or 0)] if video else []
    if tur == "pano":
        vf, q = "scale=w='min(iw,2200)':h='min(ih,2200)':force_original_aspect_ratio=decrease:force_divisible_by=2", "5"
    elif tur == "kare":
        vf, q = "scale=w='min(iw,1400)':h='min(ih,1400)':force_original_aspect_ratio=decrease:force_divisible_by=2", "6"
    elif tur == "afis":
        vf, q = "scale=w='min(iw,960)':h='min(ih,960)':force_original_aspect_ratio=decrease:force_divisible_by=2", "6"
    else:  # durak: kare kırpım
        vf, q = "scale=360:360:force_original_aspect_ratio=increase,crop=360:360", "4"
    return ff(*on, "-i", kaynak, "-frames:v", "1", "-vf", vf, "-q:v", q, "-update", "1", hedef, zaman=90)


def durak_kaynaklari(v, ayar):
    secim = (ayar.get("durak_kareleri") or {}).get(v["ad"], {})
    sur = v.get("surumler") or []
    cik = {}
    for dk in DURAKLAR:
        e = secim.get(dk)
        if e and e.get("dosya") and os.path.exists(yol(e["dosya"])):
            cik[dk] = (yol(e["dosya"]), e.get("t"))
    guncel = next((s for s in sur if s.get("guncel")), None)
    oniz = sorted([s for s in sur if "onizleme" in s["ad"].lower() and s.get("tur") == "surum"],
                  key=lambda s: -(s.get("mtime_ms") or 0))
    if "video" not in cik and guncel and os.path.exists(yol(guncel["url"])):
        cik["video"] = (yol(guncel["url"]), max(0.5, (guncel.get("sure") or 3) * 0.35))
    if "onizleme" not in cik and oniz and os.path.exists(yol(oniz[0]["url"])):
        cik["onizleme"] = (yol(oniz[0]["url"]), max(0.5, (oniz[0].get("sure") or 3) * 0.35))
    if "kareler" not in cik:
        for tur in v.get("kareler") or []:
            x = (tur.get("panolar") or tur.get("kareler") or [None])[0]
            if x and os.path.exists(yol(x["url"])):
                cik["kareler"] = (yol(x["url"]), None)
                break
    if "kesim" not in cik:
        aday = oniz[-1] if oniz else (sorted(sur, key=lambda s: s.get("mtime_ms") or 0)[0] if sur else None)
        if aday and os.path.exists(yol(aday["url"])):
            cik["kesim"] = (yol(aday["url"]), 1.0)
    return cik


def izleme_adaylari(v):
    sur = v.get("surumler") or []
    bilinen = {s["url"]: s for s in sur}
    sec = []

    def ekle(u):
        if u and u in bilinen and u not in sec:
            sec.append(u)

    for s in sur:
        if s.get("guncel"):
            ekle(s["url"])
    for f in ((v.get("sonraki") or {}).get("dosyalar") or []):
        if f.get("tur") == "video":
            ekle(f.get("url"))
    for g in (v.get("gunluk") or [])[:1]:
        for f in g.get("dosyalar") or []:
            if f.get("tur") == "video":
                ekle(f.get("url"))
    for s in sorted([s for s in sur if s.get("tur") == "degisen"], key=lambda s: -(s.get("mtime_ms") or 0))[:1]:
        ekle(s["url"])
    for s in sorted([s for s in sur if "onizleme" in s["ad"].lower()], key=lambda s: -(s.get("mtime_ms") or 0))[:2]:
        ekle(s["url"])
    cik = [(u, bilinen[u].get("sure")) for u in sec[:8]]
    for sh in v.get("shorts") or []:
        if sh.get("url") and ("onay" in (sh.get("durum") or "") or (sh.get("durum") or "") == "bitti"):
            cik.append((sh["url"], None))
    return cik


def izleme_uret(kaynak, hedef, sure, zaman=1500, hizli=False):
    """İzleme kopyası üretir. zaman: bu iş için ayrılan saniye; yetmezse (None, "zaman") döner."""
    bas = time.time()
    b = probe(kaynak)
    sure = sure or b["sure"]
    if not b["v"]:
        return None, "okunamadı"
    if sure and sure > UZUN:
        return None, "uzun"
    boyut = os.path.getsize(kaynak)
    if boyut <= VIDEO_UST_SINIR and b["v"] == "h264" and b["a"] in ("aac", None):
        ok, hata = ff("-i", kaynak, "-c", "copy", "-movflags", "+faststart", hedef, zaman=max(10, zaman))
        if ok:
            return {"kopya": True, "yukseklik": b["h"]}, None
    vk = VIDEO_UST_SINIR * 8 / max(sure, 1) / 1000 * 0.93 - 96
    kisa = min(b["w"], b["h"]) or 1080
    H = 1080 if (vk >= 2800 and kisa >= 1080) else 720 if vk >= 1000 else 540 if vk >= 550 else None
    if not H:
        return None, "uzun"
    if hizli:
        H = min(H, 720)
    H = min(H, kisa)
    vk = min(vk, {1080: 4500, 720: 2600, 540: 1500}.get(H, 2600))
    olcek = "scale=-2:%d" % H if b["w"] >= b["h"] else "scale=%d:-2" % H
    for deneme in (1.0, 0.8):
        kalan = zaman - (time.time() - bas)
        if kalan < 15:
            return None, "zaman"
        ok, hata = ff("-i", kaynak, "-vf", olcek, "-c:v", "libx264", "-preset", "ultrafast" if hizli else "veryfast",
                      "-crf", "22", "-maxrate", "%dk" % (vk * deneme), "-bufsize", "%dk" % (vk * deneme * 2),
                      "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "96k", "-ac", "2", "-movflags", "+faststart",
                      hedef, zaman=kalan)
        if not ok:
            return None, "zaman" if hata == "zaman aşımı" else (hata or "hata")
        if os.path.getsize(hedef) <= 20.5e6:
            return {"kopya": False, "yukseklik": H}, None
    return None, "büyük"


def guncelle(videosuz=False, butce=None):
    bas = time.time()
    d = pano_verisi()
    ayar = oku_json(AYAR_DOSYASI, {})
    varlik = oku_json(VARLIK_DOSYASI, {})
    durum = Durum()
    os.makedirs(os.path.join(BURASI, "k"), exist_ok=True)
    os.makedirs(os.path.join(BURASI, "v"), exist_ok=True)
    cikti = {"arac": ARAC_SURUMU, "uretildi_ms": int(time.time() * 1000), "pano_uretildi_ms": d.get("uretildi_ms"),
             "k": {}, "p": {}, "v": {}, "durak": {}, "atlanan": {}}
    isler = []  # (kaynak, rel, tur, t, kayit)

    def is_ekle(kaynak, rel, tur, t, kayit):
        if not os.path.exists(kaynak):
            return
        kayit()
        isler.append((kaynak, rel, tur, t))

    for v in d.get("videolar", []):
        for tur in v.get("kareler") or []:
            for x in (tur.get("panolar") or []):
                rel = "k/%s.jpg" % kimlik(x["url"])
                is_ekle(yol(x["url"]), rel, "pano", None, lambda u=x["url"], r=rel: cikti["k"].__setitem__(u, r))
            for x in (tur.get("kareler") or []):
                rel = "k/%s.jpg" % kimlik(x["url"])
                is_ekle(yol(x["url"]), rel, "pano" if x["ad"].startswith("_") else "kare", None,
                        lambda u=x["url"], r=rel: cikti["k"].__setitem__(u, r))
        for s in v.get("surumler") or []:
            rel = "k/p_%s.jpg" % kimlik(s["url"])
            is_ekle(yol(s["url"]), rel, "afis", max(0.5, (s.get("sure") or 3) * 0.35),
                    lambda u=s["url"], r=rel: cikti["p"].__setitem__(u, r))
        for sh in v.get("shorts") or []:
            if sh.get("url"):
                rel = "k/p_%s.jpg" % kimlik(sh["url"])
                is_ekle(yol(sh["url"]), rel, "afis", 2.0, lambda u=sh["url"], r=rel: cikti["p"].__setitem__(u, r))
        cikti["durak"][v["ad"]] = {}
        for dk, (kaynak, t) in durak_kaynaklari(v, ayar).items():
            rel = "k/d_%s_%s.jpg" % (v["ad"], dk)
            is_ekle(kaynak, rel, "durak", t, lambda a=v["ad"], k=dk, r=rel: cikti["durak"][a].__setitem__(k, r))

    yapilacak = [i for i in isler if not durum.taze(i[1], i[0], i[3])]
    hatalar = []

    def calis(i):
        kaynak, rel, tur, t = i
        ok, hata = resim_uret(kaynak, os.path.join(BURASI, rel), tur, t)
        return i, ok, hata

    with concurrent.futures.ThreadPoolExecutor(4) as havuz:
        for i, ok, hata in havuz.map(calis, yapilacak):
            if ok:
                durum.isaretle(i[1], i[0], i[3])
            else:
                hatalar.append("%s: %s" % (i[1], hata))
    durum.yaz()
    print("görüntü: %d iş, %d yeni, %d hata, %.0f sn" % (len(isler), len(yapilacak) - len(hatalar), len(hatalar), time.time() - bas), flush=True)

    yuklenecek = []
    kalan_is = 0
    uretilen = 0
    for v in d.get("videolar", []):
        adaylar = izleme_adaylari(v)
        # daha önce yüklenmiş izleme kopyaları, aday listesinden düşse de izlenebilir kalır
        for s in v.get("surumler") or []:
            if s["url"] in varlik and all(s["url"] != a[0] for a in adaylar):
                adaylar.append((s["url"], s.get("sure")))
        for url, sure in adaylar:
            kaynak = yol(url)
            if not os.path.exists(kaynak):
                cikti["atlanan"][url] = "yok"
                continue
            rel = "v/%s.mp4" % kimlik(url)
            hedef = os.path.join(BURASI, rel)
            if not durum.taze(rel, kaynak):
                if videosuz:
                    cikti["atlanan"][url] = "bekliyor"
                    kalan_is += 1
                    continue
                imza = durum.imza(kaynak)
                dn = durum.d.get(rel + "#deneme") or [None, 0]
                sayi = dn[1] if dn[0] == imza else 0
                if sayi >= 2:
                    cikti["atlanan"][url] = "yavaş"
                    continue
                pay = 1500 if butce is None else butce - (time.time() - bas) - 8
                if pay < (100 if uretilen else 20):
                    cikti["atlanan"][url] = "bekliyor"
                    kalan_is += 1
                    continue
                t0 = time.time()
                bilgi, neden = izleme_uret(kaynak, hedef, sure, zaman=pay, hizli=sayi >= 1)
                uretilen += 1
                if not bilgi:
                    if neden == "zaman":
                        if pay >= 100:
                            durum.d[rel + "#deneme"] = [imza, sayi + 1]
                            durum.yaz()
                        cikti["atlanan"][url] = "bekliyor"
                        kalan_is += 1
                    else:
                        cikti["atlanan"][url] = neden
                    print("izleme atlandı (%s): %s" % (neden, os.path.basename(kaynak)), flush=True)
                    continue
                durum.isaretle(rel, kaynak)
                durum.d[rel + "#bilgi"] = bilgi
                durum.yaz()
                print("izleme: %s -> %s (%.1f MB, %.0f sn)" % (os.path.basename(kaynak), rel, os.path.getsize(hedef) / 1e6, time.time() - t0), flush=True)
            bilgi = durum.d.get(rel + "#bilgi") or {}
            kayit = {"d": rel, "boyut": os.path.getsize(hedef), "yukseklik": bilgi.get("yukseklik"), "asset": None}
            va = varlik.get(url)
            if va and va.get("imza") == durum.imza(kaynak):
                kayit["asset"] = va.get("asset")
            else:
                yuklenecek.append((rel, os.path.basename(kaynak), url))
            cikti["v"][url] = kayit

    with open(CIKTI, "w", encoding="utf-8") as f:
        f.write("window.BANT_VERI = " + json.dumps(cikti, ensure_ascii=False, separators=(",", ":")) + ";\n")
    with tarfile.open(PAKET, "w") as tar:
        tar.add(VERI_DOSYASI, arcname="pano-veri.js")
        tar.add(CIKTI, arcname="bant-veri.js")
        for rel in sorted(set(list(cikti["k"].values()) + list(cikti["p"].values()) +
                              [r for dk in cikti["durak"].values() for r in dk.values()])):
            p = os.path.join(BURASI, rel)
            if os.path.exists(p):
                tar.add(p, arcname=rel)
    print("bant verisi: %d kare, %d afiş, %d izleme kopyası; paket %.1f MB" % (
        len(cikti["k"]), len(cikti["p"]), len(cikti["v"]), os.path.getsize(PAKET) / 1e6), flush=True)
    for h_ in hatalar[:12]:
        print("uyarı:", h_, flush=True)
    for rel, ad, url in yuklenecek:
        print("yüklenecek: %s <- %s | %s" % (rel, ad, url), flush=True)
    print("kalan izleme kopyası: %d" % kalan_is, flush=True)
    print("bitti, %.0f sn" % (time.time() - bas), flush=True)


def varlik_yaz(url, adres):
    d = pano_verisi()
    durum = Durum()
    kaynak = yol(url)
    if not os.path.exists(kaynak):
        print("kaynak yok:", kaynak)
        return 1
    varlik = oku_json(VARLIK_DOSYASI, {})
    varlik[url] = {"asset": adres, "imza": durum.imza(kaynak)}
    yaz_json(VARLIK_DOSYASI, varlik)
    print("kaydedildi:", os.path.basename(kaynak), "->", adres)
    return 0


if __name__ == "__main__":
    a = sys.argv[1:]
    if not a or a[0] == "surum":
        print(ARAC_SURUMU)
    elif a[0] == "guncelle":
        butce = None
        if "--sure" in a:
            try:
                butce = float(a[a.index("--sure") + 1])
            except Exception:
                butce = 150.0
        guncelle(videosuz="--videosuz" in a, butce=butce)
    elif a[0] == "varlik" and len(a) == 3:
        sys.exit(varlik_yaz(a[1], a[2]))
    else:
        print(__doc__)
        sys.exit(2)
