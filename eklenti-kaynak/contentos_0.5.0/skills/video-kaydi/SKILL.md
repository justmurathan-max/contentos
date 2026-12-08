---
user-invocable: false
name: video-kaydi
description: "Video kaydının düzeni: ContentOS klasörü, video başına klasör, durum.json alanları, günlük, devir notu, sürüm adları. Yeni bir video kaydı açılırken, bir adım ya da iş bitip kayıt yazılırken, \"hangi sürümdeyiz\", \"ne onaylandı\", \"ne eksik\" sorularında ve bir bilginin nereye yazılacağı belirsizken açılır."
---

# Video kaydı

Her videonun nerede kaldığını, neyin onaylandığını ve neyin eksik olduğunu tutan kayıt. Hafızan değil bu dosyalar çalışır. Murathan'ın panodaki notları, onayları ve seçimleri panonun veritabanındadır (`contentos:pano`); kayıt onların sonucunu ve videonun Mac'teki gerçeğini tutar.

## Klasör

```
ContentOS/
  OKU.md
  GECIS-NOTU.md
  pano/
    prototip/        panonun kodu, sahne motoru, medya kopyaları, OKU.md (contentos:pano)
    aktar/           panoya giden medyanın kaynakları
  videolar/
    <video-adi>/
      durum.json     tek konum kaydı
      gunluk.md      sürüm, revizyon ve devir notları, yalnız ekleme
      kaynak/        ham çekim, mikrofon kaydı, script (ya da yolları)
      kurgu/         kelime zamanları, kesim listesi, kurgu haritası, plan, hattın kodu
      malzeme/       ekran kayıtları, ekran görüntüleri, stok, AI B-roll
      surumler/      teslim edilen videolar ve değişiklik derlemeleri
```

- `<video-adi>` kısa, küçük harf, tireli: `ajan`, `kendini-egit`. Panodaki id aynıdır.
- Büyük dosyalar kopyalanmaz: ham çekim ve hattın çalışma klasörü yerinde kalır, yolu `durum.json`a yazılır.
- Bu klasörlerden başkasını açmazsın. Hattın betikleri ve ara dosyaları `hat_klasoru`nda durur.

## durum.json

```json
{
  "ad": "ajan",
  "baslik": "Videonun çalışma başlığı",
  "acildi": "2026-10-23",
  "guncellendi": "2026-11-20",
  "asama": 8,
  "asama_adi": "Revizyon turları",
  "sonraki_adim": "Sıra Murathan'da: v17'nin değişen yerine onay (panoda Video durağı).",
  "surum": "v17",
  "surum_dosyasi": "son teslim edilen videonun yolu",
  "cozunurluk": "1080p",
  "sure": "28:54",
  "kaynak": { "video": "yol", "ses": "yol ya da null", "script": "yol ya da belge adı", "fps": 25, "cozunurluk": "4K", "renk": "yapıldı, kimin ve neyle" },
  "hat_klasoru": "betiklerin, planın ve parçaların durduğu klasör",
  "onaylar": { "harita": "2026-10-26", "stil_karesi": "2026-10-26", "onizleme": "2026-10-27", "son_surum": null },
  "acik_malzeme": [ { "kod": "SR-13", "zaman": "25:54", "ne": "ekran kaydı, 24 sn", "kimde": "Murathan" } ],
  "acik_notlar": [ "kullanıcının verip henüz uygulanmamış notları ve bekleyen kararlar" ],
  "motora_cekilecek": [ "bu videoya özel kalan betik ya da ayar" ],
  "shorts": [ { "no": "11", "baslik": "…", "tarz": "Tarz 3", "durum": "onay bekliyor", "dosya": "yol" } ],
  "takvim": { "long": { "gun": "2026-12-01", "saat": "19:00" }, "shorts": { "short-11": { "gun": "2026-12-03", "saat": "" } } }
}
```

- `asama` hat sırasındaki numaradır (0 kayıt, 1 ham kesim, 2 kesim önerisi, 3 kurgu haritası, 4 sahneler, 5 birleştirme, 6 ses ve müzik, 7 denetim ve teslim, 8 revizyon turları, 9 son sürüm, 10 shorts). Panodaki durak `akis`tadır.
- `sonraki_adim` kimde olduğuyla başlar: «Sıra Claude'da: …» ya da «Sıra Murathan'da: …». İlk cümle tek başına okunur; yeni sohbet işe buradan başlar. Ayrıntı sonraki cümlelere gider.
- `onaylar` kilitlerin kaydıdır: tarih varsa onaylı, `null` ise onay bekliyor. Değer tarihle başlar; neyin onaylandığı yazılacaksa tarihten sonra gelir ("2026-11-21: önizleme v8 onaylandı").
- `takvim` panonun Takvim'inden yazılır; Claude platforma yüklemez, takvim plandır.
- Bilinmeyen alan uydurulmaz; `null` kalır.
- Tarihler mutlak (YYYY-AA-GG). "Yarın", "bugün" yazılmaz.

## gunluk.md

En yeni üstte, tarihli bloklar. Her teslimde bir blok:

```
## 2026-11-15 · v16
- Ne değişti: ekran kayıtları ve görüntüler yerleşti (23 yer).
- Hangi notla: Murathan'ın malzeme teslimi.
- Yeniden çizilen parçalar: 8 9 12 13 …
- Açık kalan: SR-13, SS-05.
- Dosyalar: surumler/Ajan_2026-11-15_v16_1080p.mp4, surumler/v16_degisiklikler.mp4.
```

Kullanıcının notunu kendi kelimeleriyle yazarsın. Reddedilen sürüm de yazılır ("v3 bütün olarak reddedildi"), ki önerileri geri gelmesin.

Bütün video olmayan bir dosya teslim ettiğinde (kısa önizleme, sahne derlemesi, değişiklik derlemesi) bloğa dosyanın videonun hangi aralıklarını kapsadığını yazarsın: "Kesitler: 0:00–0:42 → video 3:10–3:52; 0:42–1:15 → video 7:05–7:38". Murathan panoda o dosyanın üstüne not alır; notun zamanı bu satırla videonun zamanına çevrilir.

## Devir notu

Bir iş (durak, bölüm ya da revizyon turu) bitince yazılır (çekirdek, "Bir sohbet, bir iş"). Yeni sohbet işe bu bloktan başlar; o sohbeti hiç görmemiş biri okuyup sürdürebilecek kadar açık yazılır.

```
## 2026-12-02 · devir
- Biten: Harita durağında yapı ve haberler; ikisi panoda onaylı.
- Sıradaki: Sıra Claude'da: Harita'nın siyah ekran türü (yer ve cümle), sonra Murathan'ın onayı.
- Dosyalar ve betikler: kurgu/harita_v1.json; kurgu/kod/harita_kur.py; panonun gömülü verisi pano/prototip/kod/veri_kur.py (harita bölümü).
- Açık: 3. bölümün haberi için Türkçe kaynak bulunamadı; Murathan'a soruldu (panoda not).
- Öğrenilen (henüz kural değil): bu videoda bölüm başları müzik değişimiyle çakışmıyor.
```

Aynı anda `durum.json`da `sonraki_adim` ve `guncellendi`, panoda `pano/kontrol.ozet` yazılır. Bu işte yazılan ya da değişen kod ve girdiler Mac'e yedeklenir; blokta yolları durur.

## Sürüm adları

`<VideoAdi>_<tarih>_v<no>_<1080p|4K>.mp4`. Önizleme `onizleme_<konu>_<tarih>.mp4`, değişiklik derlemesi `v<no>_degisiklikler.mp4`. Eski sürüm silinmez, üstüne yazılmaz.

## Dosyaların yeri ve adı

- Kare turu: `kurgu/kareler_<konu>/`. Yan yana pano görseli `_pano_<konu>.jpg`, tek kareler kendi adıyla.
- Teslim edilen video ve önizleme: `surumler/` içinde. Değişiklik derlemesi sürümle aynı numarayı taşır (`…_v8_degisen_yer.mp4` ya da `v16_degisiklikler.mp4`).
- Harita: `kurgu/harita*.json` (panonun Harita ekranına gömülür). Malzeme listesi: `kurgu/malzeme*.md`.
- Dosya adında boşluk olmaz.
- Murathan'ın bakmasını istediğin her dosya panoya önizleme kopyasıyla konur (`contentos:pano`); Mac'teki yolu kayda yazılır: `sonraki_adim`da ya da günlük bloğunun "Dosyalar:" satırında.

## Ne zaman yazılır

- Kayıt açılınca (aşama 0).
- Her adım bitince: `asama`, `sonraki_adim`, `guncellendi`.
- Her onayda: `onaylar`.
- Her teslimde: `surum`, `surum_dosyasi`, günlüğe blok.
- Malzeme istenince ve gelince: `acik_malzeme`.
- Uygulanmamış not kalınca: `acik_notlar`.
- Takvim değişince: `takvim`, günlüğe tek satır.
- İş bitince: devir bloğu.
- Her yazımdan sonra panodaki durum (`contentos:pano`): önce kayıt, sonra pano.

Dosyayı okuyup değiştirir, tamamını geri yazarsın; satır yeniden yazarak yamalamazsın. Yazdıktan sonra dosyanın geçerli JSON olduğunu denetlersin.

## Kayıt yoksa

Video üzerinde çalışılmış ama kaydı yoksa (ContentOS'tan önce başlamış iş) kaydı proje belgelerinden, panodan ve hattın klasöründen kurarsın, `acik_notlar`a "kayıt belgelerden kuruldu, doğrula" yazarsın, kullanıcıya tek cümleyle söylersin. Bilmediğin alanı sormadan önce belgede ve klasörde ararsın.
