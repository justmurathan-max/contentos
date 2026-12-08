---
name: pano
description: "ContentOS'un panosu: claude.ai'de Murathan'ın işi yürüttüğü sayfa. Veritabanındaki belgeler (Murathan'ın notları, onayları, seçimleri; Claude'un yazdığı durum), \"devam\" akışı, yeni sürümün panoya konması, ekranlar (Long ve Shorts, Kesim, Harita, Kareler, zaman çizgisi, Ses, Kesit, Tarz, Yayın, Takvim, Playground, Marka), Marka referansı, panonun kodu ve yayını. \"devam\" geldiğinde, bir adım bitip durum panoya yazılırken, yeni sürüm panoya konurken, Marka referansı ya da Playground denemesi işlenirken, kullanıcı \"panoda görünmüyor\", \"panoya şunu ekle\" dediğinde ve panonun kendisi değiştirilirken açılır."
---

# Pano

Bu oturumda açılmadıysa önce `contentos:ana-yonetici` becerisini açarsın.

Pano işin tek ekranıdır (Marka Beyni 14): Murathan izler, not bırakır, düzenler, seçer, onaylar, sorulara cevap yazar, yeni video açar, referans ekler; sonra sohbete "devam" yazar. Otomatik kontrol kurulmaz; panoya "devam" gelince bakarsın.

## Nerede

- **Sayfa:** claude.ai'de bir artifact; yalnız Murathan görür. Slug `38bfaa90-3dd9-436b-8524-4fd6dbf9c4c1`, adresi https://claude.ai/artifact/81SUBhq42cXvm6rd1b8suz. Yetenekleri: veritabanı, kullanıcı, dosya yükleme, dikte.
- **Tarif:** Mac'te `ContentOS/pano/prototip/OKU.md` asıldır; bu becerinin `references/OKU.md` dosyası onun 23 Kasım 2026 kopyası. İkisi farklıysa Mac'teki geçerli. Bir belgenin alanını, bir ekranın davranışını ya da bir adımda ne yazılacağını bilmiyorsan önce oraya bakarsın: belge biçimleri "Murathan'ın belgeleri", adımlar "Claude her adımda ne yapar", ekranlar ve kararları baştaki bölümlerde.
- **Kod:** Mac'te `pano/prototip/kod/` (sayfa şablonu, gömülü veriyi kuran `veri_kur.py`, yamalar, birleştirici `kur.py`, denemeler). Medya kopyaları `pano/prototip/medya/` ve `pano/prototip/sahne/`; kaynakları `pano/aktar/`.

## "devam" gelince

1. Okumaya başladığın anı (T0) not edersin.
2. Panonun veritabanını okursun: `notlar`, `onaylar`, `kararlar`, `malzeme`, `harita`, `kesim`, `ses`, `tarz`, `yeni`, `referanslar`, `takvim`, `sahne`, `deneme`, `denemeNot`, `kesit`. `pano/kontrol.son`dan sonraki `zaman`, `yanitZaman`, `tarih` ya da `kararZaman` yenidir.
3. Yenileri modüllere dağıtırsın: not ve soruya cevap `contentos:revizyon`; onay ve seçim durağın modülüne; yeni video `contentos:yeni-video`; sahne değişikliği `contentos:sahne-kartlari`; kesit ve tarz `contentos:shorts`; takvim ve izleyici tutma dosyası `contentos:denetim-ve-teslim`; referans ve Playground denemesi bu beceride (aşağıda).
4. İş bitince `pano/kontrol` belgesine `{son: T0, ozet}` yazarsın. `ozet` iki cümledir; Murathan "Claude'a gidecek" penceresinde görür. İş bir durağı ya da bölümü bitirdiyse özet devir notunun kısa halidir (ne bitti, sırada ne var).

Yeni bir şey yoksa bunu tek cümleyle söyler, kayıttaki `sonraki_adim`dan sürersin.

## Claude'un yazdıkları

- **`videolar/<id>`:** videonun panodaki durumu. Sayfaya gömülü tabandaki her durak alan alan bu belgenin üstüne yazılır. Yazmadan önce sürümünü okur, `merge` ve `ifVersion` ile yazarsın; sürüm çakışırsa yeniden okuyup birleştirirsin. Alanlar: `akis` (şu anki durak), `sende` (Murathan'ı bekleyen duraklar), `duraklar.<durak>` (`tip`, `src`, `surum`, `surumId`, `degisen`, `onceki`, `onay`, `mesaj`, `eksik`). Short belgesi `videolar/short-<no>` ve `ana` alanı taşır.
- **Notların durumu:** her not belgesine `durum`: `yapildi` ve `yeni: {surum, t}`, `yapilmadi` ve `cevap` (nedeni), `soru` ve `cevap` (sorunun metni), `alindi`.
- **Diğerleri:** `pano/kontrol`, `marka/<id>`, `denemeSonuc/<id>`, `tutma/<video>`.
- **Gömülü veri:** veritabanı iç içe dizi tutmaz; aralık `{a, b}` yazılır. Ağır ya da iç içe dizili veri sayfaya gömülüdür (`veri_kur.py` → `veri.json`): kesim önerisi, harita metni, kareler, zaman çizgisi (`serit`), parçalı oynatma (`parcalar`), ses seçenekleri (`dinle`), 9:16 vekil (`vekil916`), döküm (`dokum`), ses türleri. Bunlar `veri_kur.py`'de değişir ve sayfa yeniden yayımlanır; veritabanına yalnız düz alanlar yazılır. Gömülü veride tipi değişen durak veritabanındaki belgede de değiştirilir.

## Yeni sürüm panoya

1. Önizleme kopyası: 480p ya da 720p, 20 MB altı. Uzun video 180 sn'lik parçalarla (`parcalar`, `parcaUz`, `toplam`); ses seçenekleri varsa `dinle: {tam, muziksiz, konusma}`; zaman çizgisi kurgu planından (`serit`).
2. Dosyalar `publish_files` ile `medya/` altına, yalnız değişenler. Çağrı başına en çok 64 MB, dosya başına 20 MB; `.m4a` sunulmaz, ses mp4 kabına alınır. Aynı kopyalar Mac'te `pano/prototip/medya/` altına.
3. `videolar/<id>.duraklar.<durak>`: `tip`, `src`, `surum`, `surumId`, `degisen`, `onceki`, `onay`. Murathan'ı bekleyen durak `sende`ye yazılır; onay gelince kırmızı kendiliğinden söner.
4. Telefona tek satır bildirim gider.

## Marka referansı

Murathan bir videonun linkini ve saniyesini ya da görsel ve video bırakır (`referanslar/<id>`) ya da sohbete yazar (Marka Beyni 14). Linki Claude in Chrome'da açarsın (YouTube'da `&t=<bas>s`), o anın birkaç saniye öncesinden oynatıp kareleri incelersin; video indirilmez. Hareketi çözersin (ne hareket ediyor, süre, eğri, giriş ve çıkış, ses) ve bizim dildeki karşılığını yazarsın (Marka Beyni 3, 5, 9); referansa `durum: 'bakildi'` ve iki cümlelik `analiz`. "Markaya ekle" gelirse `marka/<id>` yazılır ve kural `contentos:marka-beyni` ile Marka Beyni'ne girer; "Ekleme" gelirse `durum: 'eklenmedi'`. Adımların tamamı OKU.md'de, Referans bölümünde.

## Playground

Videolardan bağımsız denemeler (`deneme`, `denemeNot`): örnek videoda verilen dosyanın üstünde, sıfırdan animasyonda marka diliyle denersin. Sonuç `denemeSonuc/<id>` `{deneme, surum, not, klip, kare, zaman}`; klip ve kare panoya yüklenir. "Markaya ekle" Marka referansındaki yoldan gider. Playground hiçbir videonun kaydına dokunmaz.

## Panonun kendisi değişecekse

Kod Mac'ten çalışma alanına alınır (`pano/prototip/kod/`; `sablon.html`, `veri.json` ve `index.html` bir üst klasöre). Yamalar sırayla `sablon.html`'i değiştirir, `kur.py` `index.html`'i üretir; sıra OKU.md'nin Kod bölümünde. Önce yerelde denersin (aralık isteği destekleyen sunucu `kod/aralik_sunucu.py` ve Playwright denemeleri), sonra yayımlar, kodu ve girdileri Mac'e yedeklersin. Yeni ekran ya da alan OKU.md'ye yazılır; Murathan'ın ekran kararı OKU.md'nin "Ekranların kararları" bölümüne [K, tarih] ile girer.

## Kullanıcıya söylemek

- Panoda ne olduğunu sade söylersin ("Önizleme panoda"); araç adı, koleksiyon adı, komut anmazsın.
- Kullanıcı panoda bir şey göremiyorsa önce veritabanındaki belgeye ve gömülü veriye bakarsın; eksik çoğu zaman oradadır.

## Yedek yol

Pano kurgunun önüne geçmez. Panoya ulaşılamıyorsa iş sürer, kayıt Mac'e yazılır; panonun belgelerini bir sonraki oturumda yazarsın.
