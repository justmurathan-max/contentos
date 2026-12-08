#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ContentOS panosunun aracı.

Kayıtları (videolar/<video>/durum.json, gunluk.md) ve klasörleri okur,
panonun verisini pano-veri.js dosyasına yazar. Sayfa (pano.html) o dosyayı okur.

  python3 pano-arac.py guncelle      kayıtları oku, veriyi yaz (komut verilmezse bu çalışır)
  python3 pano-arac.py izle          kayıt değiştikçe veriyi kendiliğinden yenile (Ctrl+C ile durur)
  python3 pano-arac.py izle --ac     aynısı, sayfayı da tarayıcıda açar
  python3 pano-arac.py odak --girdi - <<'EOF'      şu an kartını yaz (alanlar JSON; kesme işareti sorun olmaz)
  {"video": "kendini-egit", "durum": "bekliyor", "adim": "4/10 Sahneler",
   "not": "Kalan sahnelerin kareleri hazır.", "bekleyen": "Karelere onay ya da not.",
   "sonraki": "Kareler tamam"}
  EOF
  python3 pano-arac.py odak --video kendini-egit --durum calisiyor --not "Bütün video çiziliyor."
  python3 pano-arac.py odak --video kendini-egit --sil
  python3 pano-arac.py surum         aracın sürümünü yaz

Araç kayıtları yalnız okur. Yazdığı her şey pano klasöründe kalır.
Yalnız standart kitaplık; Python 3.8 ve üstü.
"""
import argparse
import json
import os
import re
import shutil
import subprocess
import sys
import time
from pathlib import Path
from urllib.parse import quote

ARAC_SURUMU = "0.2.0"

PANO = Path(os.path.abspath(os.path.dirname(__file__)))
CONTENTOS = PANO.parent
VIDEOLAR = CONTENTOS / "videolar"
# Mac'te «Claude Video Edit» klasörü; Claude'un kabuğunda bağlı klasörlerin üstü.
KOK = CONTENTOS.parent  # 28 Kasım 2026: ContentOS kökün hemen altında (önceden «Edit Denemeleri» içindeydi)

SAYFA = PANO / "pano.html"
VERI = PANO / "pano-veri.js"
ODAK = PANO / "odak.json"
AYAR = PANO / "pano-ayar.json"
MARKA = PANO / "marka-beyni.md"
MARKA_GUNLUK = PANO / "marka-gunlugu.md"
SURE_ONBELLEK = PANO / ".sure-onbellek.json"

ASAMALAR = [
    "Kayıt", "Ham kesim", "Kesim önerisi", "Kurgu haritası", "Sahneler",
    "Kamera ve birleştirme", "Ses ve müzik", "Denetim ve teslim",
    "Revizyon turları", "Son sürüm", "Shorts",
]
# anahtar, görünen ad, onayın beklenmeye başladığı aşama
KILITLER = [
    ("harita", "Harita", 3),
    ("stil_karesi", "Stil karesi", 4),
    ("onizleme", "Önizleme", 5),
    ("son_surum", "Son sürüm", 7),
]
VIDEO_UZANTI = {".mp4", ".mov", ".m4v", ".webm"}
RESIM_UZANTI = {".jpg", ".jpeg", ".png", ".webp", ".gif"}
STANDART_ALT = {"surumler", "kurgu", "malzeme", "kaynak"}
ODAK_DURUM = ("basladi", "calisiyor", "bekliyor", "bitti", "hata")
ODAK_OMUR_SAAT = 18        # onay bekleyen kart en çok bu kadar yaşar
ODAK_CALISMA_SAAT = 4      # "çalışıyor" kartı yenilenmezse bu kadar sonra düşer
TARIH = re.compile(r"\d{4}-\d{2}-\d{2}")
DOSYA_ADI = re.compile(r"[\w\-.%]+\.(?:mp4|mov|m4v|webm|jpe?g|png|webp)(?![\w])", re.I)
YOL_AYRACI = set(" \t(«\"'“‘:,;[")


# ---------------------------------------------------------------- yardımcılar

def oku_metin(p):
    try:
        return p.read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError):
        return None


def oku_json(p, deneme=1):
    """(veri, hata) döner. Dosya o an yazılıyorsa birkaç kez yeniden dener."""
    hata = None
    for i in range(deneme):
        try:
            return json.loads(p.read_text(encoding="utf-8")), None
        except FileNotFoundError:
            return None, "dosya yok"
        except (OSError, ValueError) as e:
            hata = "%s: %s" % (type(e).__name__, e)
            if i + 1 < deneme:
                time.sleep(0.4)
    return None, hata


def yaz(p, metin):
    # Bağlı klasörde silme kapalı olabilir: geçici dosya ve yer değiştirme yok, yerinde yazılır.
    with open(str(p), "w", encoding="utf-8") as f:
        f.write(metin)


def ms(st):
    return int(st.st_mtime * 1000)


def url(p):
    """Sayfadan dosyaya göreli adres. Sayfa nerede açılırsa açılsın çalışır."""
    rel = os.path.relpath(str(p), str(PANO))
    return "/".join(quote(parca, safe="") for parca in rel.split(os.sep))


def goreli(p, taban):
    try:
        return os.path.relpath(str(p), str(taban)).replace(os.sep, "/")
    except ValueError:
        return str(p)


def ayar_oku():
    veri, _ = oku_json(AYAR)
    if not isinstance(veri, dict):
        veri = {}
    veri.setdefault("ben", "Murathan")
    veri.setdefault("kok_adi", "Claude Video Edit")
    if not isinstance(veri.get("ekip"), list):
        veri["ekip"] = ["Claude", "Murathan", "Berk", "Eren"]
    if not isinstance(veri.get("ek_klasorler"), dict):
        veri["ek_klasorler"] = {}
    return veri


def coz(yol, video_dir, kok_adi="Claude Video Edit"):
    """Kayıttaki yolu diskteki yola çevirir.

    Kayıtlarda yol üç biçimde geçiyor: videonun klasörüne göre (surumler/x.mp4),
    kök klasöre göre (Videolar/…, Kutuphane/…) ya da kökün adıyla
    (Claude Video Edit/…). Döner: (Path ya da None, var) ; var True, False
    ya da None (klasör bu ortamda görünmüyor, bilinemiyor).
    """
    if not yol or not isinstance(yol, str):
        return None, None
    if re.match(r"^[a-z]+://", yol):
        return None, None
    p = Path(yol)
    if p.is_absolute():
        return p, p.exists()
    parcalar = p.parts
    if not parcalar:
        return None, None
    adaylar = [video_dir / yol, KOK / yol]
    if len(parcalar) > 1:
        adaylar.append(KOK.joinpath(*parcalar[1:]))
    adaylar.append(CONTENTOS / yol)
    for a in adaylar:
        if a.exists():
            return a, True
    ilk = parcalar[0]
    if ilk in STANDART_ALT:
        return video_dir / yol, False
    if ilk.strip() == kok_adi.strip() or ilk.strip() == KOK.name.strip():
        if len(parcalar) == 1:
            return KOK, None
        tahmin = KOK.joinpath(*parcalar[1:])
        return tahmin, (False if (KOK / parcalar[1]).exists() else None)
    if (KOK / ilk).exists():
        return KOK / yol, False
    return KOK / yol, None


# ---------------------------------------------------------------- kayıt okuma

def oku_gunluk(p):
    metin = oku_metin(p)
    if metin is None:
        return []
    bloklar, acik = [], None
    for satir in metin.replace("\r", "").split("\n"):
        if satir.startswith("## "):
            baslik = satir[3:].strip()
            m = TARIH.search(baslik)
            acik = {"baslik": baslik, "tarih": m.group(0) if m else None, "satirlar": []}
            bloklar.append(acik)
        elif acik is not None:
            acik["satirlar"].append(satir.rstrip())
    for b in bloklar:
        while b["satirlar"] and not b["satirlar"][-1].strip():
            b["satirlar"].pop()
        while b["satirlar"] and not b["satirlar"][0].strip():
            b["satirlar"].pop(0)
    return bloklar


def gunluk_bul(bloklar, adlar, surum_no=None):
    """Bir dosyayı ya da klasörü anan en yeni günlük kaydının sırası."""
    adlar = [a for a in adlar if a]
    for i, b in enumerate(bloklar):
        metin = b["baslik"] + "\n" + "\n".join(b["satirlar"])
        if any(a in metin for a in adlar):
            return i
    if surum_no:
        desen = re.compile(r"(?<![\w])v%s(?![\w])" % re.escape(surum_no))
        for i, b in enumerate(bloklar):
            if desen.search(b["baslik"]):
                return i
    return None


def ilk_cumle(metin):
    metin = (metin or "").strip()
    m = re.match(r"^(.+?[.!?])(?:\s+|$)", metin, re.S)
    if not m:
        return metin, ""
    return m.group(1).strip(), metin[m.end():].strip()


def kimde_bul(metin, ekip=()):
    """Sıradaki adım cümlesinden işin kimde olduğunu çıkarır.

    «Sıra Claude'da …» diye başlıyorsa oradan; yoksa ilk cümlede ekipten birinin
    adı «Murathan'da», «Eren'de» biçiminde geçiyorsa ondan. Bulamazsa None.
    """
    metin = metin or ""
    m = re.match(r"\s*Sıra\s+([^\s'’(:,.]+)(?:['’]?\s*[dt][ae])?", metin)
    if m:
        kim = m.group(1)
        return "sen" if kim.lower() in ("sende", "sen") else kim
    ilk, _ = ilk_cumle(metin)
    for ad in ekip:
        if re.search(r"(?<![\w])%s['’][dt][ae](?![\w])" % re.escape(ad), ilk):
            return ad
    return None


def sade_cumle(ozet, dosyalar):
    """Sıradaki adımın kısa hali: baştaki «Sıra X'da:» ve dosya yolu taşıyan parantezler çıkar.

    Kimde olduğu rozetle, dosya düğmeyle gösterildiği için kartta ikinci kez yazılmaz.
    """
    metin = re.sub(r"^\s*Sıra\s+\S+(?:\s*\([^)]*\))?\s*:\s*", "", ozet or "")
    for p in dosyalar:
        metin = re.sub(r"\s*\([^()]*%s[^()]*\)" % re.escape(p.name), "", metin)
    metin = re.sub(r"\s+([;,.:])", r"\1", metin).strip()
    if metin:
        metin = {"i": "İ", "ı": "I"}.get(metin[0], metin[0].upper()) + metin[1:]
    return metin


def taraf_bul(kim, ben):
    if not kim:
        return None
    if kim.lower() in ("claude", "contentos"):
        return "ajan"
    return "insan"


def onaylar_cikar(d):
    asama = d.get("asama") if isinstance(d.get("asama"), int) else -1
    onaylar = d.get("onaylar") if isinstance(d.get("onaylar"), dict) else {}
    cikti, bilinen = [], set()
    for anahtar, ad, esik in KILITLER:
        bilinen.add(anahtar)
        cikti.append(onay_satiri(anahtar, ad, onaylar.get(anahtar), asama, esik))
    for anahtar, deger in onaylar.items():
        if anahtar not in bilinen:
            cikti.append(onay_satiri(anahtar, anahtar.replace("_", " ").capitalize(), deger, asama, 99))
    return cikti


def onay_satiri(anahtar, ad, deger, asama, esik):
    if deger:
        metin = deger if isinstance(deger, str) else json.dumps(deger, ensure_ascii=False)
        tarihler = TARIH.findall(metin)
        ayrinti = metin.strip()
        if tarihler and ayrinti == tarihler[0]:
            ayrinti = ""
        return {"anahtar": anahtar, "ad": ad, "durum": "onayli",
                "tarih": max(tarihler) if tarihler else None, "ayrinti": ayrinti}
    durum = "bekliyor" if asama >= esik else "sirada"
    return {"anahtar": anahtar, "ad": ad, "durum": durum, "tarih": None, "ayrinti": ""}


def bahsedilenler(metin, tabanlar):
    """Metinde adı geçen ve diskte duran medya dosyaları, geçtiği sırayla (Path listesi).

    ContentOS teslim ettiği dosyayı kayda yoluyla yazar («Dosyalar: surumler/x.mp4»).
    Yol boşluk içerebildiği için dosya adının önündeki metinden olası yollar denenir,
    diskte bulunan en uzunu alınır.
    """
    bulunan, gorulen = [], set()
    metin = metin or ""
    for m in DOSYA_ADI.finditer(metin):
        ad = m.group(0)
        on = metin[max(0, m.start() - 220):m.start()]
        adaylar = [ad]
        if on.endswith("/"):
            for j in range(len(on) - 1, -1, -1):
                if on[j] == "\n":
                    break
                if j == 0 or on[j - 1] in YOL_AYRACI or on[j - 1] == "\n":
                    adaylar.append(on[j:] + ad)
        for aday in sorted(set(adaylar), key=len, reverse=True):
            yer = None
            for taban in tabanlar:
                try:
                    c = taban / aday
                    if c.is_file():
                        yer = c
                        break
                except (OSError, ValueError):
                    continue
            if yer is not None:
                anahtar = os.path.normpath(os.path.abspath(str(yer)))
                if anahtar not in gorulen:
                    gorulen.add(anahtar)
                    bulunan.append(Path(anahtar))
                break
    return bulunan


def dosya_ozeti(p):
    uzanti = p.suffix.lower()
    return {"ad": p.name, "url": url(p), "tur": "video" if uzanti in VIDEO_UZANTI else "resim"}


# ---------------------------------------------------------------- süre ölçümü

_sure = {"veri": None, "kirli": False, "arac": False}


def _ffprobe():
    if _sure["arac"] is False:
        yollar = os.environ.get("PATH", "") + os.pathsep + "/opt/homebrew/bin" + os.pathsep + "/usr/local/bin"
        _sure["arac"] = shutil.which("ffprobe", path=yollar)
    return _sure["arac"]


def sure_olc(p, st):
    """Videonun süresi (sn). ffprobe yoksa ya da ölçemezse None; sonuç önbelleğe yazılır."""
    if _sure["veri"] is None:
        veri, _ = oku_json(SURE_ONBELLEK)
        _sure["veri"] = veri if isinstance(veri, dict) else {}
    anahtar = "%s|%d|%d" % (goreli(p, KOK), st.st_size, int(st.st_mtime))
    if anahtar in _sure["veri"]:
        return _sure["veri"][anahtar]
    arac = _ffprobe()
    if not arac:
        return None
    try:
        cikti = subprocess.run(
            [arac, "-v", "error", "-show_entries", "format=duration", "-of", "default=nw=1:nk=1", str(p)],
            stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, timeout=12)
        sure = round(float(cikti.stdout.decode("utf-8", "replace").strip()), 2)
    except (OSError, ValueError, subprocess.SubprocessError):
        return None
    _sure["veri"][anahtar] = sure
    _sure["kirli"] = True
    return sure


def sure_onbellek_yaz(gecerli):
    if not _sure["kirli"] or _sure["veri"] is None:
        return
    veri = {k: v for k, v in _sure["veri"].items() if k in gecerli}
    try:
        yaz(SURE_ONBELLEK, json.dumps(veri, ensure_ascii=False, indent=0))
    except OSError:
        pass
    _sure["veri"], _sure["kirli"] = veri, False


# ---------------------------------------------------------------- klasör tarama

def gorunur(p):
    return not p.name.startswith(".")


def tara_surumler(d, video_dir, ekler, bloklar, kok_adi, kullanilan, anilan=()):
    bulunan = {}

    def ekle(p, guncel=False):
        if p.suffix.lower() not in VIDEO_UZANTI:
            return
        try:
            st = p.stat()
        except OSError:
            return
        anahtar = os.path.abspath(str(p))
        if anahtar in bulunan:
            bulunan[anahtar]["guncel"] = bulunan[anahtar]["guncel"] or guncel
            return
        ad = p.name
        govde = p.stem
        tur = "degisen" if re.search(r"degisen|degisiklik", ad, re.I) else "surum"
        grup = re.sub(r"(_(degisen_yer|degisiklikler|degisiklik|1080p|720p|4k|2160p))+$", "", govde, flags=re.I)
        m = re.search(r"(?:^|_)v(\d+[a-z]?)(?=_|$)", govde, re.I)
        no = m.group(1) if m else None
        sure = sure_olc(p, st)
        kullanilan.add("%s|%d|%d" % (goreli(p, KOK), st.st_size, int(st.st_mtime)))
        bulunan[anahtar] = {
            "ad": ad, "url": url(p), "yer": goreli(p.parent, KOK),
            "boyut": st.st_size, "mtime_ms": ms(st), "tur": tur, "grup": grup,
            "no": no, "sure": sure, "guncel": guncel,
            "gunluk": gunluk_bul(bloklar, [ad], no),
        }

    sdir = video_dir / "surumler"
    if sdir.is_dir():
        for p in sorted(sdir.iterdir()):
            if p.is_file() and gorunur(p) and not p.name.startswith("_"):
                ekle(p)
    p, var = coz(d.get("surum_dosyasi"), video_dir, kok_adi)
    if p is not None and var:
        ekle(p, guncel=True)
    for ek in ekler:
        p, var = coz(ek, video_dir, kok_adi)
        if p is None or not var:
            continue
        if p.is_dir():
            for alt in sorted(p.iterdir()):
                if alt.is_file() and gorunur(alt) and not alt.name.startswith("_"):
                    ekle(alt)
        else:
            ekle(p)
    for p in anilan:
        ekle(p)
    liste = sorted(bulunan.values(), key=lambda x: -x["mtime_ms"])
    return liste


def tara_kareler(video_dir, ekler, bloklar, kok_adi, anilan=()):
    klasorler = []
    kurgu = video_dir / "kurgu"
    if kurgu.is_dir():
        for p in sorted(kurgu.iterdir()):
            if p.is_dir() and p.name.lower().startswith("kare"):
                klasorler.append((p, p.name))
    for ek in ekler:
        p, var = coz(ek, video_dir, kok_adi)
        if p is None or not var or not p.is_dir():
            continue
        klasorler.append((p, p.name))
        for alt in sorted(p.iterdir()):
            if alt.is_dir() and gorunur(alt) and not alt.name.startswith("_"):
                klasorler.append((alt, p.name + "/" + alt.name))
    turlar = []
    for klasor, etiket in klasorler:
        try:
            dosyalar = [p for p in sorted(klasor.iterdir())
                        if p.is_file() and gorunur(p) and p.suffix.lower() in RESIM_UZANTI]
        except OSError:
            continue
        if not dosyalar:
            continue
        panolar, kareler, en_yeni = [], [], 0
        for p in dosyalar:
            try:
                st = p.stat()
            except OSError:
                continue
            en_yeni = max(en_yeni, ms(st))
            kayit = {"ad": p.name, "url": url(p)}
            (panolar if p.name.lower().startswith("_pano") else kareler).append(kayit)
        turlar.append({
            "ad": etiket, "yer": goreli(klasor, KOK), "mtime_ms": en_yeni,
            "panolar": panolar, "kareler": kareler,
            "gunluk": gunluk_bul(bloklar, [klasor.name + "/", klasor.name + " "]),
        })
    taranan = set(os.path.normpath(os.path.abspath(str(k))) for k, _ in klasorler)
    gruplar = {}
    for p in anilan:
        ust = os.path.normpath(os.path.abspath(str(p.parent)))
        if ust not in taranan:
            gruplar.setdefault(ust, []).append(p)
    for ust, dosyalar in gruplar.items():
        panolar, kareler, en_yeni = [], [], 0
        for p in sorted(dosyalar):
            try:
                st = p.stat()
            except OSError:
                continue
            en_yeni = max(en_yeni, ms(st))
            kayit = {"ad": p.name, "url": url(p)}
            (panolar if p.name.lower().startswith("_pano") else kareler).append(kayit)
        if panolar or kareler:
            klasor = Path(ust)
            turlar.append({
                "ad": "/".join(klasor.parts[-2:]), "yer": goreli(klasor, KOK), "mtime_ms": en_yeni,
                "panolar": panolar, "kareler": kareler, "anilan": True,
                "gunluk": gunluk_bul(bloklar, [x["ad"] for x in panolar + kareler]),
            })
    turlar.sort(key=lambda x: -x["mtime_ms"])
    return turlar


def tara_haritalar(video_dir, ekler, kok_adi):
    bulunan = {}

    def ekle(p):
        try:
            st = p.stat()
        except OSError:
            return
        bulunan[os.path.abspath(str(p))] = {
            "ad": p.name, "url": url(p), "yer": goreli(p.parent, KOK),
            "boyut": st.st_size, "mtime_ms": ms(st)}

    kurgu = video_dir / "kurgu"
    if kurgu.is_dir():
        for p in sorted(kurgu.iterdir()):
            if p.is_file() and p.suffix.lower() in (".html", ".htm") and "harita" in p.name.lower():
                ekle(p)
    for ek in ekler:
        p, var = coz(ek, video_dir, kok_adi)
        if p is not None and var and p.is_file():
            ekle(p)
    return sorted(bulunan.values(), key=lambda x: -x["mtime_ms"])


def tara_malzeme(video_dir):
    kurgu = video_dir / "kurgu"
    adaylar = []
    if kurgu.is_dir():
        for p in kurgu.iterdir():
            if p.is_file() and p.suffix.lower() == ".md" and p.name.lower().startswith("malzeme"):
                try:
                    adaylar.append((p.stat().st_mtime, p))
                except OSError:
                    pass
    if not adaylar:
        return None
    adaylar.sort()
    zaman, p = adaylar[-1]
    metin = oku_metin(p)
    if metin is None:
        return None
    return {"ad": p.name, "mtime_ms": int(zaman * 1000), "md": metin, "eski_sayisi": len(adaylar) - 1}


def gelen_malzeme(video_dir):
    m = video_dir / "malzeme"
    if not m.is_dir():
        return []
    try:
        return sorted(p.name for p in m.iterdir() if p.is_file() and gorunur(p))
    except OSError:
        return []


# ---------------------------------------------------------------- odak ("şu an")

def odak_oku():
    veri, _ = oku_json(ODAK)
    return veri if isinstance(veri, dict) else {}


def odak_gecerli(o, simdi_ms, kayit_ms=0):
    """Kart yalnız tazeyken geçerli: süresi dolmamış ve durum kaydından eski değil.

    Sıra hep önce kayıt, sonra karttır; kayıt karttan yeniyse kartı yazan iş bitmiş
    ya da yarıda kalmıştır, pano kayıttaki son duruma döner.
    """
    if not isinstance(o, dict) or not isinstance(o.get("zaman_ms"), (int, float)):
        return False
    omur = ODAK_CALISMA_SAAT if o.get("durum") in ("basladi", "calisiyor") else ODAK_OMUR_SAAT
    if simdi_ms - o["zaman_ms"] >= omur * 3600 * 1000:
        return False
    return not (kayit_ms and kayit_ms > o["zaman_ms"] + 5000)


# ---------------------------------------------------------------- veriyi toplama

def video_topla(video_dir, ayar, odaklar, simdi_ms, uyarilar, kullanilan, deneme):
    ad = video_dir.name
    ben = ayar["ben"]
    kok_adi = ayar["kok_adi"]
    durum_dosyasi = video_dir / "durum.json"
    d, hata = oku_json(durum_dosyasi, deneme)
    try:
        kayit_ms = ms(durum_dosyasi.stat())
    except OSError:
        kayit_ms = 0
    if not isinstance(d, dict):
        uyarilar.append("%s: durum kaydı okunamadı (%s)." % (ad, hata or "biçim beklenen gibi değil"))
        return {"ad": ad, "baslik": ad, "kayit_hatasi": hata or "biçim beklenen gibi değil", "kayit_ms": kayit_ms}

    ek = ayar["ek_klasorler"].get(ad) if isinstance(ayar["ek_klasorler"].get(ad), dict) else {}

    def ekler(anahtar):
        deger = ek.get(anahtar)
        return [x for x in deger if isinstance(x, str)] if isinstance(deger, list) else []

    bloklar = oku_gunluk(video_dir / "gunluk.md")
    sonraki = d.get("sonraki_adim") if isinstance(d.get("sonraki_adim"), str) else ""
    notlar = [n for n in (d.get("acik_notlar") or []) if isinstance(n, str)]

    # Kayıtta adı geçen dosyalar: videonun klasörüne, hat klasörüne ya da köke göre yazılmış olabilir.
    tabanlar = [video_dir]
    hat, hat_var = coz(d.get("hat_klasoru"), video_dir, kok_adi)
    if hat is not None and hat_var and hat.is_dir():
        tabanlar.append(hat)
    tabanlar += [KOK, CONTENTOS]
    sonraki_dosyalar = bahsedilenler(sonraki, tabanlar)
    anilan = list(sonraki_dosyalar)
    for n in notlar:
        anilan += bahsedilenler(n, tabanlar)
    for b in bloklar:
        gecen = bahsedilenler(b["baslik"] + "\n" + "\n".join(b["satirlar"]), tabanlar)
        b["dosyalar"] = [dosya_ozeti(p) for p in gecen]
        anilan += gecen
    anilan_video = [p for p in anilan if p.suffix.lower() in VIDEO_UZANTI]
    anilan_resim = [p for p in anilan if p.suffix.lower() in RESIM_UZANTI]

    surumler = tara_surumler(d, video_dir, ekler("surumler"), bloklar, kok_adi, kullanilan, anilan_video)
    kareler = tara_kareler(video_dir, ekler("kareler"), bloklar, kok_adi, anilan_resim)
    haritalar = tara_haritalar(video_dir, ekler("haritalar"), kok_adi)

    asama = d.get("asama") if isinstance(d.get("asama"), int) else None
    ozet, devam = ilk_cumle(sonraki)
    kim = kimde_bul(sonraki, ayar["ekip"])

    son_dosya, son_var = coz(d.get("surum_dosyasi"), video_dir, kok_adi)
    son = None
    if d.get("surum_dosyasi"):
        son = {"yol": d.get("surum_dosyasi"), "var": son_var,
               "url": url(son_dosya) if son_dosya is not None else None}
        if son_var is False:
            uyarilar.append("%s: kayıttaki son sürüm dosyası yerinde değil (%s)." % (ad, d.get("surum_dosyasi")))

    shorts = []
    for s in d.get("shorts") if isinstance(d.get("shorts"), list) else []:
        if not isinstance(s, dict):
            continue
        p, var = coz(s.get("dosya"), video_dir, kok_adi)
        shorts.append({
            "no": s.get("no"), "baslik": s.get("baslik"), "tarz": s.get("tarz"),
            "durum": s.get("durum"), "dosya": s.get("dosya"),
            "url": url(p) if p is not None else None, "var": var,
            "ad": p.name if p is not None else None})

    malzeme = [m for m in (d.get("acik_malzeme") or []) if isinstance(m, dict)]
    onaylar = onaylar_cikar(d)

    odak = odaklar.get(ad)
    if not odak_gecerli(odak, simdi_ms, kayit_ms):
        odak = None
    if odak:
        kim_o = odak.get("kimde")
        if not kim_o:
            kim_o = "sen" if odak.get("durum") == "bekliyor" else (
                "Claude" if odak.get("durum") in ("basladi", "calisiyor") else None)
        if kim_o:
            kim = kim_o

    kaynak = d.get("kaynak") if isinstance(d.get("kaynak"), dict) else {}
    return {
        "ad": ad,
        "baslik": d.get("baslik") or ad,
        "acildi": d.get("acildi"),
        "guncellendi": d.get("guncellendi"),
        "kayit_ms": kayit_ms,
        "asama": asama,
        "asama_adi": d.get("asama_adi") or (ASAMALAR[asama] if asama is not None and 0 <= asama < len(ASAMALAR) else None),
        "sonraki": {"ozet": ozet, "devam": devam, "sade": sade_cumle(ozet, sonraki_dosyalar),
                    "dosyalar": [dosya_ozeti(p) for p in sonraki_dosyalar]},
        "kim": kim,
        "taraf": taraf_bul(kim, ben),
        "odak": odak,
        "surum": d.get("surum"),
        "son_dosya": son,
        "cozunurluk": d.get("cozunurluk"),
        "sure": d.get("sure"),
        "fps": kaynak.get("fps") if isinstance(kaynak.get("fps"), (int, float)) else 25,
        "kaynak": {k: kaynak.get(k) for k in ("video", "ses", "script", "fps", "cozunurluk") if kaynak.get(k) is not None},
        "onaylar": onaylar,
        "acik_malzeme": malzeme,
        "gelen_malzeme": gelen_malzeme(video_dir),
        "acik_notlar": notlar,
        "motora_cekilecek": [n for n in (d.get("motora_cekilecek") or []) if isinstance(n, str)],
        "shorts": shorts,
        "gunluk": bloklar,
        "surumler": surumler,
        "kareler": kareler,
        "haritalar": haritalar,
        "malzeme_listesi": tara_malzeme(video_dir),
    }


def bekleyenler_cikar(videolar, ben):
    """Kayıtlardan çıkan, birinde bekleyen işler: onay bekleyen kilitler ve eksik malzeme."""
    liste = []
    for v in videolar:
        if v.get("kayit_hatasi"):
            continue
        o = v.get("odak")
        if o and o.get("durum") == "bekliyor" and o.get("bekleyen"):
            liste.append({"video": v["ad"], "kim": o.get("kimde") or ben, "tur": "odak", "ne": o["bekleyen"]})
        elif v.get("taraf") == "insan" and v.get("sonraki", {}).get("ozet"):
            kim = ben if v.get("kim") == "sen" else v.get("kim")
            liste.append({"video": v["ad"], "kim": kim, "tur": "sira", "ne": v["sonraki"].get("sade") or v["sonraki"]["ozet"]})
        for k in v.get("onaylar", []):
            if k["durum"] == "bekliyor":
                liste.append({"video": v["ad"], "kim": ben, "tur": "onay", "ne": k["ad"] + " onayı"})
        for m in v.get("acik_malzeme", []):
            liste.append({"video": v["ad"], "kim": str(m.get("kimde") or "belirsiz"), "tur": "malzeme",
                          "kod": m.get("kod"), "zaman": m.get("zaman"), "ne": m.get("ne") or ""})
        for s in v.get("shorts", []):
            if isinstance(s.get("durum"), str) and "onay bekliyor" in s["durum"]:
                liste.append({"video": v["ad"], "kim": ben, "tur": "onay",
                              "ne": "Short %s onayı: %s" % (s.get("no") or "", s.get("baslik") or "")})
    for b in liste:
        b["bende"] = ben.lower() in b["kim"].lower() or b["kim"].lower() in ("sen", "sende")
    sira = {"odak": 0, "sira": 1, "onay": 2, "malzeme": 3}
    liste.sort(key=lambda b: sira.get(b["tur"], 9))  # kararlı sıralama: tür içinde video sırası korunur
    return liste


def topla(deneme=1):
    simdi_ms = int(time.time() * 1000)
    ayar = ayar_oku()
    odaklar = odak_oku()
    uyarilar, kullanilan, videolar = [], set(), []
    if VIDEOLAR.is_dir():
        for vdir in sorted(VIDEOLAR.iterdir()):
            if not vdir.is_dir() or vdir.name.startswith((".", "_")):
                continue
            if not (vdir / "durum.json").exists():
                continue
            videolar.append(video_topla(vdir, ayar, odaklar, simdi_ms, uyarilar, kullanilan, deneme))
    else:
        uyarilar.append("videolar klasörü bulunamadı: %s" % goreli(VIDEOLAR, KOK))
    videolar.sort(key=lambda v: (v.get("guncellendi") or "", v.get("kayit_ms") or 0), reverse=True)
    sure_onbellek_yaz(kullanilan)

    marka = None
    metin = oku_metin(MARKA)
    if metin:
        gunluk = oku_metin(MARKA_GUNLUK)
        marka = {"md": metin, "mtime_ms": ms(MARKA.stat()), "gunluk_md": gunluk,
                 "gunluk_mtime_ms": ms(MARKA_GUNLUK.stat()) if gunluk else None}

    son_odak = None
    for v in videolar:
        o = v.get("odak")
        if o and (son_odak is None or o["zaman_ms"] > son_odak["zaman_ms"]):
            son_odak = dict(o, video=v["ad"])

    return {
        "surum": 1,
        "arac": ARAC_SURUMU,
        "uretildi_ms": simdi_ms,
        "ben": ayar["ben"],
        "asamalar": ASAMALAR,
        "odak": son_odak,
        "videolar": videolar,
        "bekleyenler": bekleyenler_cikar(videolar, ayar["ben"]),
        "marka_beyni": marka,
        "uyarilar": uyarilar,
    }


# ---------------------------------------------------------------- komutlar

def guncelle(sessiz=False, deneme=1):
    veri = topla(deneme)
    yaz(VERI, "window.PANO_VERI = " + json.dumps(veri, ensure_ascii=False, separators=(",", ":")) + ";\n")
    if not sessiz:
        print("pano güncellendi: %d video" % len(veri["videolar"]))
        for v in veri["videolar"]:
            if v.get("kayit_hatasi"):
                print("  %s: KAYIT OKUNAMADI (%s)" % (v["ad"], v["kayit_hatasi"]))
                continue
            print("  %s: aşama %s/10, %d sürüm dosyası, %d kare turu, %d harita sayfası, %d günlük kaydı" % (
                v["ad"], v["asama"] if v["asama"] is not None else "?", len(v["surumler"]),
                len(v["kareler"]), len(v["haritalar"]), len(v["gunluk"])))
        for u in veri["uyarilar"]:
            print("  uyarı: " + u)
    return veri


def parmak_izi():
    iz = []

    def bak(p):
        try:
            st = p.stat()
            iz.append((str(p), st.st_mtime_ns, st.st_size))
        except OSError:
            iz.append((str(p), 0, 0))

    for p in (ODAK, AYAR, MARKA, MARKA_GUNLUK):
        bak(p)
    ayar = ayar_oku()
    if VIDEOLAR.is_dir():
        bak(VIDEOLAR)
        for v in sorted(VIDEOLAR.iterdir()):
            if not v.is_dir() or v.name.startswith((".", "_")):
                continue
            bak(v / "durum.json")
            bak(v / "gunluk.md")
            for alt in ("surumler", "kurgu", "malzeme"):
                d = v / alt
                if not d.is_dir():
                    continue
                bak(d)
                try:
                    girdiler = sorted(d.iterdir())
                except OSError:
                    continue
                for p in girdiler:
                    if p.name.startswith("."):
                        continue
                    if p.is_dir():
                        if alt == "kurgu" and p.name.lower().startswith("kare"):
                            bak(p)
                    elif alt != "kurgu" or p.suffix.lower() in (".html", ".md"):
                        bak(p)
            ek = ayar["ek_klasorler"].get(v.name)
            if isinstance(ek, dict):
                for liste in ek.values():
                    for yol in liste if isinstance(liste, list) else []:
                        p, var = coz(yol, v, ayar["kok_adi"])
                        if p is not None and var:
                            bak(p)
    return hash(tuple(iz))


def sayfayi_ac():
    import webbrowser
    try:
        webbrowser.open(SAYFA.as_uri())
    except Exception as e:  # tarayıcı açılamazsa izleme yine sürer
        print("sayfa açılamadı (%s); pano.html dosyasına çift tıkla." % e)


def izle(ac=False, aralik=2.0):
    guncelle()
    if ac:
        sayfayi_ac()
    print("izleniyor: kayıt değiştikçe pano yenilenir. Durdurmak için Ctrl+C.")
    onceki = parmak_izi()
    try:
        while True:
            time.sleep(aralik)
            try:
                simdi = parmak_izi()
                if simdi != onceki:
                    onceki = simdi
                    time.sleep(0.3)
                    guncelle(sessiz=True, deneme=4)
                    onceki = parmak_izi()
                    print(time.strftime("%H:%M:%S") + " yenilendi")
            except Exception as e:  # tek bir okuma hatası izlemeyi düşürmesin
                print(time.strftime("%H:%M:%S") + " atlandı: %s" % e)
    except KeyboardInterrupt:
        print("\ndurdu.")


def kirp(metin, sinir=220):
    metin = " ".join((metin or "").split())
    return metin if len(metin) <= sinir else metin[: sinir - 1].rstrip() + "…"


def odak_yaz(a):
    girdi = {}
    if a.girdi:
        try:
            ham = sys.stdin.read() if a.girdi == "-" else Path(a.girdi).read_text(encoding="utf-8")
            girdi = json.loads(ham)
            if not isinstance(girdi, dict):
                raise ValueError("JSON bir nesne olmalı")
        except (OSError, ValueError) as e:
            print("girdi okunamadı: %s" % e)
            return 2

    def al(alan, bayrak):
        deger = bayrak if bayrak else girdi.get(alan)
        return deger if isinstance(deger, str) and deger.strip() else None

    video = al("video", a.video)
    adlar = sorted(p.name for p in VIDEOLAR.iterdir() if p.is_dir() and (p / "durum.json").exists()) if VIDEOLAR.is_dir() else []
    if video not in adlar:
        print("böyle bir video kaydı yok: %s. Kayıtlı olanlar: %s" % (video, ", ".join(adlar) or "yok"))
        return 2
    odaklar = odak_oku()
    sil = a.sil or girdi.get("sil") is True
    if sil:
        odaklar.pop(video, None)
    else:
        durum = al("durum", a.durum)
        if durum not in ODAK_DURUM:
            print("durum gerekli, şunlardan biri: " + ", ".join(ODAK_DURUM))
            return 2
        o = {"durum": durum, "zaman_ms": int(time.time() * 1000)}
        adim = al("adim", a.adim)
        if adim:
            m = re.match(r"\s*(\d+)\s*/\s*(\d+)\s*(.*)$", adim)
            if m:
                o["adim"] = {"no": int(m.group(1)), "toplam": int(m.group(2)), "ad": kirp(m.group(3), 60)}
            else:
                o["adim"] = {"ad": kirp(adim, 60)}
        for alan, bayrak in (("is", a.is_), ("not", a.not_), ("bekleyen", a.bekleyen), ("sonraki", a.sonraki), ("kimde", a.kimde)):
            deger = al(alan, bayrak)
            if deger:
                o[alan] = kirp(deger)
        odaklar[video] = o
    yaz(ODAK, json.dumps(odaklar, ensure_ascii=False, indent=1) + "\n")
    veri = guncelle(sessiz=True)
    print("şu an kartı %s: %s" % ("silindi" if sil else "yazıldı (%s)" % odaklar[video]["durum"], video))
    for u in veri["uyarilar"]:
        print("  uyarı: " + u)
    return 0


def main(argv=None):
    ap = argparse.ArgumentParser(description="ContentOS panosunun aracı")
    alt = ap.add_subparsers(dest="komut")
    alt.add_parser("guncelle", help="kayıtları oku, pano verisini yaz")
    iz = alt.add_parser("izle", help="kayıt değiştikçe panoyu kendiliğinden yenile")
    iz.add_argument("--ac", action="store_true", help="sayfayı tarayıcıda aç")
    od = alt.add_parser("odak", help="şu an kartını yaz")
    od.add_argument("--video")
    od.add_argument("--girdi", help="alanları JSON olarak ver: dosya yolu ya da - (standart girdi)")
    od.add_argument("--durum", choices=ODAK_DURUM)
    od.add_argument("--is", dest="is_", help="çalışan modülün adı")
    od.add_argument("--adim", help='"5/10 Kamera ve birleştirme" gibi')
    od.add_argument("--not", dest="not_", help="şu an ne yapılıyor, tek cümle")
    od.add_argument("--bekleyen", help="kullanıcıdan ne bekleniyor, tek cümle")
    od.add_argument("--sonraki", help="kullanıcının sohbete yazacağı cümle")
    od.add_argument("--kimde", help="iş kimde: Claude, Murathan, Eren, Berk")
    od.add_argument("--sil", action="store_true", help="bu videonun şu an kartını kaldır")
    alt.add_parser("ac", help="sayfayı tarayıcıda aç")
    alt.add_parser("surum", help="aracın sürümünü yaz")
    a = ap.parse_args(argv)
    if a.komut == "surum":
        print(ARAC_SURUMU)
        return 0
    if a.komut in (None, "guncelle"):
        guncelle()
        return 0
    if a.komut == "izle":
        izle(ac=a.ac)
        return 0
    if a.komut == "odak":
        return odak_yaz(a)
    if a.komut == "ac":
        guncelle()
        sayfayi_ac()
        return 0
    return 2


if __name__ == "__main__":
    sys.exit(main())
