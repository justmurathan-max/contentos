---
name: pano
description: "ContentOS'un panosu: claude.ai'de Murathan'ın işi yürüttüğü sayfa. Veritabanındaki belgeler (Murathan'ın notları, onayları, seçimleri; Claude'un yazdığı durum), \"devam\" akışı, yeni sürümün panoya konması, ekranlar (ana ekran; aşama sayfası: solda videolar ve aşamalar, sağ üstte aşamanın işi, sağ altta sohbet; Kesim, Harita, Kareler, zaman çizgisi ve animasyon kareleri, Ses, Kesit, Tarz, Yayın, Takvim, Shorts, Playground, Marka), Marka referansı, panonun kodu ve yayını. \"devam\" geldiğinde, bir adım bitip durum panoya yazılırken, yeni sürüm panoya konurken, Marka referansı ya da Playground denemesi işlenirken, kullanıcı \"panoda görünmüyor\", \"panoya şunu ekle\" dediğinde ve panonun kendisi değiştirilirken açılır."
---

# Pano

Bu oturumda açılmadıysa önce `contentos:ana-yonetici` becerisini açarsın.

Pano işin tek ekranıdır (Marka Beyni 14): Murathan izler, not bırakır, düzenler, seçer, onaylar, sorulara cevap yazar, yeni video açar, referans ekler; sonra sohbete "devam" yazar. Otomatik kontrol kurulmaz; panoya "devam" gelince bakarsın.

## Nerede

- **Sayfa:** claude.ai'de bir artifact; yalnız Murathan görür. Slug `38bfaa90-3dd9-436b-8524-4fd6dbf9c4c1`, adresi https://claude.ai/artifact/81SUBhq42cXvm6rd1b8suz. Yetenekleri: veritabanı, kullanıcı, dosya yükleme, dikte.
- **Tarif:** Mac'te `ContentOS/pano/prototip/OKU.md` asıldır; bu becerinin `references/OKU.md` dosyası onun 2 Aralık 2026 kopyası. İkisi farklıysa Mac'teki geçerli. Bir belgenin alanını, bir ekranın davranışını ya da bir adımda ne yazılacağını bilmiyorsan önce oraya bakarsın: belge biçimleri "Murathan'ın belgeleri", adımlar "Claude her adımda ne yapar", ekranlar ve kararları baştaki bölümlerde.
- **Kod:** Mac'te `pano/prototip/kod/` (sayfa şablonu, gömülü veriyi kuran `veri_kur.py`, yamalar, birleştirici `kur.py`, denemeler). Medya kopyaları `pano/prototip/medya/` ve `pano/prototip/sahne/`; kaynakları `pano/aktar/`.

## Aşama sayfası ve sohbet (2 Ara)

Murathan işi İnceleme'nin aşama sayfasından yürütür: solda bütün videolar ve aşamaları (shortlar uzun videonun altında), sağ üstte seçili aşamanın ekranı ve onay düğmesi, sağ altta sohbet. Önizleme, Video ve Short'ta oynatıcı küçüktür; sağında zaman çizgisindeki animasyonların kareleri durur, birine basınca o an oynar.

Sohbette videonun bütün notları ve senin yazdıkların Claude'un mesajı olarak görünür:
- notun durumu (`yapildi` ve `yeni`, `yapilmadi` ve `cevap`, `soru` ve `cevap`; soruda Murathan'ın cevap kutusu),
- durağın `mesaj`ı (o durakta Murathan'a söylediğin; tarihi `guncellendi`),
- `pano/kontrol.ozet` (her videonun sohbetinde "Son bakışım").

Bunları Murathan'a yazılmış kısa cümlelerle yazarsın; araç, koleksiyon ya da komut adı geçmez. Sohbet canlı değil: Murathan'ın notunu sohbete "devam" gelince okursun.

## "devam" gelince

1. Okumaya başladığın anı (T0) not edersin.
2. Panonun veritabanını okursun: `notlar`, `onaylar`, `kararlar`, `malzeme`, `harita`, `kesim`, `ses`, `tarz`, `yeni`, `referanslar`, `takvim`, `sahne`, `deneme`, `denemeNot`, `kesit`. `pano/kontrol.son`dan sonraki `zaman`, `yanitZaman`, `tarih` ya da `kararZaman` yenidir.
3. Yenileri modüllere dağıtırsın: not ve soruya cevap `contentos:revizyon`; onay ve seçim durağın modülüne; yeni video `contentos:yeni-video`; sahne değişikliği `contentos:sahne-kartlari`; kesit ve tarz `contentos:shorts`; takvim ve izleyici tutma dosyası `contentos:denetim-ve-teslim`; referans ve Playground denemesi bu beceride (aşağıda).
4. İş bitince `pano/kontrol` belgesine `{son: T0, ozet}` yazarsın. `ozet` iki cümledir; Murathan "Claude'a gidecek" penceresinde ve her videonun sohbetinde («Son bakışım») görür. İş bir durağı ya da bölümü bitirdiyse özet devir notunun kısa halidir (ne bitti, sırada ne var).

Yeni bir şey yoksa bunu tek cümleyle söyler, kayıttaki `sonraki_adim`dan sürersin.

## Claude'un yazdıkları

- **`videolar/<id>`:** videonun panodaki durumu. Sayfaya gömülü tabandaki her durak alan alan bu belgenin üstüne yazılır. Yazmadan önce sürümünü okur, `merge` ve `ifVersion` ile yazarsın; sürüm çakışırsa yeniden okuyup birleştirirsin. Alanlar: `akis` (şu anki durak), `sende` (Murathan'ı bekleyen duraklar), `duraklar.<durak>` (`tip`, `src`, `surum`, `surumId`, `degisen`, `onceki`, `onay`, `mesaj`, `eksik`). Short belgesi `videolar/short-<no>` ve `ana` alanı taşır.
- **Notların durumu:** her not belgesine `durum`: `yapildi` ve `yeni: {surum, t}`, `yapilmadi` ve `cevap` (nedeni), `soru` ve `cevap` (sorunun metni), `alindi`.
- **Diğerleri:** `pano/kontrol`, `marka/<id>`, `denemeSonuc/<id>`, `tutma/<video>`.
- **Gömülü veri:** veritabanı iç içe dizi tutmaz; aralık `{a, b}` yazılır. Ağır ya da iç içe dizili veri sayfaya gömülüdür (`veri_kur.py` → `veri.json`): kesim önerisi, harita metni, kareler, zaman çizgisi (`serit`), parçalı oynatma (`parcalar`), ses seçenekleri (`dinle`), 9:16 vekil (`vekil916`), döküm (`dokum`), ses türleri. Bunlar `veri_kur.py`'de değişir ve sayfa yeniden yayımlanır; veritabanına yalnız düz alanlar yazılır. Gömülü veride tipi değişen durak veritabanındaki belgede de değiştirilir.

## Yeni sürüm panoya

1. Önizleme kopyası: 480p ya da 720p, 20 MB altı. Uzun video 180 sn'lik parçalarla (`parcalar`, `parcaUz`, `toplam`); ses seçenekleri varsa `dinle: {tam, muziksiz, konusma}`; zaman çizgisi kurgu planından (`serit`).
2. Zaman çizgisi (`serit`) olan durakta Berk dışındaki her öğeye küçük kare: Kareler'deki sahnesi (`kare`) ya da `img` (`medya/kare/<video>/<katman><sıra>.jpg`, 256 px, öğenin ortasından; Ajan'da `kod/veri_arayuz5.py` yazar, `kare` ile Mac'te çıkarır). Sağdaki Animasyonlar panosu bunları gösterir; karesiz öğe yalnız türüyle görünür.
3. Dosyalar `publish_files` ile `medya/` altına, yalnız değişenler. Çağrı başına en çok 64 MB, dosya başına 20 MB; `.m4a` sunulmaz, ses mp4 kabına alınır. Sürüm başına toplam 256 MiB (2 Ara'da 1,6 MiB boş); yer yetmezse önce kullanılmayan eski medya panodan çıkarılır, Mac'teki kopyası kalır. Aynı kopyalar Mac'te `pano/prototip/medya/` altına.
4. `videolar/<id>.duraklar.<durak>`: `tip`, `src`, `surum`, `surumId`, `degisen`, `onceki`, `onay`. Murathan'ı bekleyen durak `sende`ye yazılır; onay gelince kırmızı kendiliğinden söner.
5. Telefona tek satır bildirim gider.

## Marka referansı

Murathan bir videonun linkini ve saniyesini ya da görsel ve video bırakır (`referanslar/<id>`) ya da sohbete yazar (Marka Beyni 14). Linki Claude in Chrome'da açarsın (YouTube'da `&t=<bas>s`), o anın birkaç saniye öncesinden oynatıp kareleri incelersin; video indirilmez. Hareketi çözersin (ne hareket ediyor, süre, eğri, giriş ve çıkış, ses) ve bizim dildeki karşılığını yazarsın (Marka Beyni 3, 5, 9); referansa `durum: 'bakildi'` ve iki cümlelik `analiz`. "Markaya ekle" gelirse `marka/<id>` yazılır ve kural `contentos:marka-beyni` ile Marka Beyni'ne girer; "Ekleme" gelirse `durum: 'eklenmedi'`. Adımların tamamı OKU.md'de, Referans bölümünde.

## Playground

Videolardan bağımsız denemeler (`deneme`, `denemeNot`): örnek videoda verilen dosyanın üstünde, sıfırdan animasyonda marka diliyle denersin. Sonuç `denemeSonuc/<id>` `{deneme, surum, not, klip, kare, zaman}`; klip ve kare panoya yüklenir. "Markaya ekle" Marka referansındaki yoldan gider. Playground hiçbir videonun kaydına dokunmaz.

## Panonun kendisi değişecekse

Kod Mac'ten çalışma alanına alınır (`pano/prototip/kod/`; `sablon.html`, `veri.json` ve `index.html` bir üst klasöre). Yamalar sırayla `sablon.html`'i değiştirir, `kur.py` `index.html`'i üretir; sıra OKU.md'nin Kod bölümünde. Önce yerelde denersin (aralık isteği destekleyen sunucu `kod/aralik_sunucu.py` ve Playwright denemeleri), sonra yayımlar, kodu ve girdileri Mac'e yedeklersin. Aşama sayfası 2 Ara'dan beri arayüz 5 (`kod/yama_arayuz5.py`, denemesi `kod/deneme_arayuz5.py`): yeni ekran bu düzene oturur; aşamanın kendisi `#orta`da, paneli `.sag`da, notlar ve cevaplar sohbette. Yeni ekran ya da alan OKU.md'ye yazılır; Murathan'ın ekran kararı OKU.md'nin "Ekranların kararları" bölümüne [K, tarih] ile girer.

## Kullanıcıya söylemek

- Panoda ne olduğunu sade söylersin ("Önizleme panoda"); araç adı, koleksiyon adı, komut anmazsın.
- Kullanıcı panoda bir şey göremiyorsa önce veritabanındaki belgeye ve gömülü veriye bakarsın; eksik çoğu zaman oradadır.

## Yedek yol

Pano kurgunun önüne geçmez. Panoya ulaşılamıyorsa iş sürer, kayıt Mac'e yazılır; panonun belgelerini bir sonraki oturumda yazarsın.
