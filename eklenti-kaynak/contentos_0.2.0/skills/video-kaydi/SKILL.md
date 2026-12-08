---
user-invocable: false
name: video-kaydi
description: "Video kaydının düzeni: ContentOS klasörü, video başına klasör, durum.json alanları, günlük, sürüm adları ve panonun okuduğu yazım kuralları. Yeni bir video kaydı açılırken, bir adım bitip kayıt yazılırken, \"hangi sürümdeyiz\", \"ne onaylandı\", \"ne eksik\" sorularında ve bir bilginin nereye yazılacağı belirsizken açılır."
---

# Video kaydı

Her videonun nerede kaldığını, neyin onaylandığını ve neyin eksik olduğunu tutan kayıt. Hafızan değil bu dosyalar çalışır.

## Klasör

```
ContentOS/
  OKU.md
  pano/              yerel pano: sayfa, araç, şu an kartı (contentos:pano)
  videolar/
    <video-adi>/
      durum.json     tek konum kaydı
      gunluk.md      sürüm ve revizyon notları, yalnız ekleme
      kaynak/        ham çekim, mikrofon kaydı, script (ya da yolları)
      kurgu/         kelime zamanları, kesim listesi, kurgu haritası, plan
      malzeme/       ekran kayıtları, ekran görüntüleri, stok, AI B-roll
      surumler/      teslim edilen videolar ve değişiklik derlemeleri
```

- `<video-adi>` kısa, küçük harf, tireli: `ajan`, `kendini-egit`.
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
  "sonraki_adim": "Sıra Murathan'da: kalan karelere onay (pano: kurgu/kareler_v7_kalan/_pano_kalan_sahneler.jpg).",
  "surum": "v16",
  "surum_dosyasi": "son teslim edilen videonun yolu",
  "cozunurluk": "1080p",
  "sure": "28:54",
  "kaynak": { "video": "yol", "ses": "yol ya da null", "script": "yol ya da belge adı", "fps": 25, "cozunurluk": "4K" },
  "hat_klasoru": "betiklerin, planın ve parçaların durduğu klasör",
  "onaylar": { "harita": "2026-10-26", "stil_karesi": "2026-10-26", "onizleme": "2026-10-27", "son_surum": null },
  "acik_malzeme": [ { "kod": "SR-13", "zaman": "25:54", "ne": "ekran kaydı, 24 sn", "kimde": "Eren" } ],
  "acik_notlar": [ "kullanıcının verip henüz uygulanmamış notları ve bekleyen kararlar" ],
  "motora_cekilecek": [ "bu videoya özel kalan betik ya da ayar" ],
  "shorts": [ { "no": "11", "baslik": "…", "tarz": "Tarz 3", "durum": "onay bekliyor", "dosya": "yol" } ]
}
```

- `asama` hat sırasındaki numaradır (0 kayıt, 1 ham kesim, 2 kesim önerisi, 3 kurgu haritası, 4 sahneler, 5 birleştirme, 6 ses ve müzik, 7 denetim ve teslim, 8 revizyon turları, 9 son sürüm, 10 shorts).
- `sonraki_adim` kimde olduğuyla başlar: «Sıra Claude'da: …», «Sıra Murathan'da: …», «Sıra Eren'de: …». İlk cümle tek başına okunur (pano onu gösterir); ayrıntı sonraki cümlelere gider.
- `onaylar` kilitlerin kaydıdır: tarih varsa onaylı, `null` ise onay bekliyor. Değer tarihle başlar; neyin onaylandığı yazılacaksa tarihten sonra gelir ("2026-11-21: önizleme v8 onaylandı").
- Bilinmeyen alan uydurulmaz; `null` kalır.
- Tarihler mutlak (YYYY-AA-GG). "Yarın", "bugün" yazılmaz.

## gunluk.md

En yeni üstte, tarihli satırlar. Her teslimde bir blok:

```
## 2026-11-15 · v16
- Ne değişti: Eren'in ekran kayıtları ve görüntüleri yerleşti (23 yer).
- Hangi notla: kullanıcının malzeme teslimi.
- Yeniden çizilen parçalar: 8 9 12 13 …
- Açık kalan: SR-13, SS-05.
- Dosyalar: surumler/Ajan_2026-11-15_v16_1080p.mp4, surumler/v16_degisiklikler.mp4.
```

Kullanıcının notunu kendi kelimeleriyle yazarsın. Reddedilen sürüm de yazılır ("v3 bütün olarak reddedildi"), ki önerileri geri gelmesin.

Bütün video olmayan bir dosya teslim ettiğinde (kısa önizleme, sahne derlemesi, değişiklik derlemesi) bloğa dosyanın videonun hangi aralıklarını kapsadığını yazarsın: "Kesitler: 0:00–0:42 → video 3:10–3:52; 0:42–1:15 → video 7:05–7:38". Kullanıcı panoda o dosyanın üstüne not alır; notun zamanı bu satırla videonun zamanına çevrilir.

## Sürüm adları

`<VideoAdi>_<tarih>_v<no>_<1080p|4K>.mp4`. Önizleme `onizleme_<konu>_<tarih>.mp4`, değişiklik derlemesi `v<no>_degisiklikler.mp4`. Eski sürüm silinmez, üstüne yazılmaz.

## Dosyaların yeri ve adı

Pano dosyaları bu düzenden bulur; düzenin dışına yazılan dosya panoda görünmez.

- Kare turu: `kurgu/kareler_<konu>/`. Yan yana pano görseli `_pano_<konu>.jpg`, tek kareler kendi adıyla.
- Teslim edilen video ve önizleme: `surumler/` içinde. Değişiklik derlemesi sürümle aynı numarayı taşır (`…_v8_degisen_yer.mp4` ya da `v16_degisiklikler.mp4`).
- Harita sayfası: `kurgu/harita*.html`. Malzeme listesi: `kurgu/malzeme*.md`.
- Dosya adında boşluk olmaz.
- Kullanıcının bakmasını istediğin her dosya kayda yoluyla yazılır: `sonraki_adim`da ve günlük bloğunun "Dosyalar:" satırında. Yol videonun klasörüne, hat klasörüne ya da kök klasöre göre olabilir. Bu düzenin dışında duran dosya (hat klasöründeki önizleme gibi) panoya yalnız böyle girer.

## Ne zaman yazılır

- Kayıt açılınca (aşama 0).
- Her adım bitince: `asama`, `sonraki_adim`, `guncellendi`.
- Her onayda: `onaylar`.
- Her teslimde: `surum`, `surum_dosyasi`, günlüğe blok.
- Malzeme istenince ve gelince: `acik_malzeme`.
- Uygulanmamış not kalınca: `acik_notlar`.
- Her yazımdan sonra pano yenilenir (`contentos:pano`): önce kayıt, sonra pano.

Dosyayı okuyup değiştirir, tamamını geri yazarsın; satır yeniden yazarak yamalamazsın. Yazdıktan sonra dosyanın geçerli JSON olduğunu denetlersin.

## Kayıt yoksa

Video üzerinde çalışılmış ama kaydı yoksa (ContentOS'tan önce başlamış iş) kaydı proje belgelerinden ve hattın klasöründen kurarsın, `acik_notlar`a "kayıt belgelerden kuruldu, doğrula" yazarsın, kullanıcıya tek cümleyle söylersin. Bilmediğin alanı sormadan önce belgede ve klasörde ararsın.
