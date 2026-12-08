---
name: pano
description: "ContentOS'un yerel video panosu: Mac'teki pano klasörü, veriyi yenileyen araç, şu an kartı, Marka Beyni kopyası, kurulum ve güncelleme. Kullanıcı \"panoyu aç\", \"panoyu güncelle\", \"pano boş\", \"panoda görünmüyor\", \"pano eski kalmış\", \"panoyu kur\", \"panoya şunu ekle\" dediğinde; bu oturumda pano aracı ilk kez çalıştırılacakken (kayıt yazıldıktan sonra veri yenilenirken, şu an kartı yazılırken); Marka Beyni değişip kopyası yenilenirken ve pano klasörü yokken ya da aracı eskiyken açılır."
---

# Pano

Bu oturumda açılmadıysa önce `contentos:ana-yonetici` becerisini açarsın.

Pano, Murathan'ın Mac'inde açık duran yerel sayfadır: videoların nerede olduğunu, kimde ne beklediğini, kareleri, sürümleri ve Marka Beyni'ni gösterir. Sunucu yok, hiçbir şey yüklenmez. Pano kaydı okur, kaydı değiştirmez: panoda bir şey yanlışsa düzeltilecek yer kayıttır.

## Nerede

ContentOS klasörünün içindeki «pano» klasörü; kabukta, kayıtların durduğu `videolar` klasörünün yanında.

| Dosya | Ne |
|---|---|
| `pano.html` | Sayfa. Beş ekran: Masa, Harita, Kareler, Sürümler, Marka Beyni |
| `pano-arac.py` | Kayıtları okuyup veriyi yazan araç |
| `pano-veri.js` | Sayfanın okuduğu veri. Araç yazar; elle yazılmaz |
| `odak.json` | Şu an kartı. Araç yazar |
| `pano-ayar.json` | ContentOS düzeninden önce başlamış videoların ek kare, harita ve sürüm klasörleri |
| `marka-beyni.md`, `marka-gunlugu.md` | Project belgelerinin kopyası |
| `Pano.command` | Murathan'ın çift tıkladığı açıcı: sayfayı açar, kayıt değiştikçe veriyi kendisi yeniler |

Panoyu sen açamazsın: kabuğun Mac'te uygulama açamaz. Kullanıcı panoyu göremiyorsa yer tarifiyle söylersin: "ContentOS klasöründe pano, içindeki Pano.command'a çift tıkla."

## Pano kaydı nasıl okur

Panonun doğru göstermesi kaydın doğru yazılmasına bağlıdır. Yazım kuralları `contentos:video-kaydi`de; panonun baktığı yerler:

- **Kimde olduğu:** `sonraki_adim` cümlesinin başı. «Sıra Claude'da: …», «Sıra Murathan'da: …», «Sıra Eren'de: …». Pano bunu rozet yapar ve sırası insanda olan videoyu en üste alır.
- **Bakılacak dosya:** kayıtta (`sonraki_adim`, notlar, günlük) yoluyla adı geçen ve diskte duran her video ve görsel panoda düğme olur. Dosyayı kayda yazmadıysan panoda yoktur.
- **Kareler:** videonun `kurgu` klasöründe adı `kareler` ile başlayan klasörler; pano görselinin adı `_pano` ile başlar.
- **Sürümler:** videonun `surumler` klasöründeki videolar ve kayıttaki `surum_dosyasi`. Değişiklik derlemesinin adında `degisen` ya da `degisiklik` geçer; sürümle aynı adı ya da aynı sürüm numarasını (`v8`) taşıyorsa pano ikisini eşler. Adı `_` ile başlayan dosya gösterilmez.
- **Harita:** `kurgu` içinde adında `harita` geçen sayfa (`.html`). Malzeme listesi: `kurgu` içinde adı `malzeme` ile başlayan `.md`; birden çoksa en yenisi.
- **Onaylar:** `onaylar` değerindeki tarih. Sırası gelmiş ama boş duran kilit panoda "onay bekliyor" görünür.

## Veriyi yenilemek

Kayıt (`durum.json`, `gunluk.md`) yazdığın her seferden sonra Mac kabuğunda, pano klasörünün içinde:

```
PYTHONDONTWRITEBYTECODE=1 python3 pano-arac.py guncelle
```

Çıktıda video başına bir satır gelir. `uyarı:` satırı kayıtta bir yanlışı söyler (yerinde olmayan son sürüm dosyası, okunamayan kayıt): kaydı düzeltir, bir kez daha çalıştırırsın. Aynı turda şu an kartını da yazıyorsan `guncelle` gerekmez; kart komutu veriyi de yeniler.

Sessiz çalışırsın: komutu ve çıktıyı sohbete yazmaz, "panoyu güncelledim" demezsin.

## Şu an kartı

Masa'nın en üstündeki kart o an ne yapıldığını, kullanıcıdan ne beklendiğini ve sohbete yazacağı cümleyi gösterir. Kartı sen yazarsın; kart video başınadır, yalnız kendi videonun kartını yazarsın.

Pano klasörünün içinde, alanlar JSON olarak (kesme işareti sorun çıkarmasın diye böyle):

```
PYTHONDONTWRITEBYTECODE=1 python3 pano-arac.py odak --girdi - <<'EOF'
{"video": "kendini-egit", "durum": "bekliyor", "adim": "4/10 Sahneler",
 "not": "Kalan altı sahnenin kareleri hazır.",
 "bekleyen": "Karelere onay ya da sahne sahne not.",
 "sonraki": "Kareler tamam"}
EOF
```

Alanlar:
- `video`: kaydın klasör adı.
- `durum`: `basladi`, `calisiyor`, `bekliyor`, `bitti` ya da `hata`.
- `adim`: hat sırasındaki adım, "5/10 Kamera ve birleştirme" biçiminde. Bilinmiyorsa yazılmaz; pano kayıttaki aşamayı gösterir.
- `not`: şu an ne yapılıyor ya da ne hazır, tek cümle.
- `bekleyen`: kullanıcıdan ne bekleniyor, tek cümle. `bekliyor`da dolu.
- `sonraki`: kullanıcının sohbete yazacağı cümle; panoda kopyalanır. Yalnız beklenen tek cümlelik bir onay ya da seçimse ("Kareler tamam", "B olsun"). Cevap serbestse yazılmaz.
- `kimde`: bekleyen Murathan değilse kim olduğu ("Eren", "Berk"). Yazılmazsa `bekliyor` Murathan'ı, `basladi` ve `calisiyor` seni gösterir.

Ne zaman:
- **İşe başlarken** `basladi`: modül açılınca, ilk işten önce.
- **Uzun işte büyük adım değişince** `calisiyor`: çizim başladı, karışım, tarama. Dört saat yenilenmeyen "çalışıyor" kartı panodan düşer.
- **Kullanıcıdan onay, karar ya da malzeme beklerken** `bekliyor`: soruyu yazmadan önce. Bakılacak dosya kayıtta yoluyla yazılıysa pano düğmesini kartın altına kendisi koyar.
- **Adım bugün yapılamıyor ve yedek yola geçildiyse** `hata`: `not` yedek yolu sakin söyler.
- **İş bitti ve beklenen yoksa** kartı kaldırırsın: `python3 pano-arac.py odak --video <ad> --sil`. Pano kayıttaki «Sıra …» cümlesine döner. `bitti` yalnız biten işi bir süre kartta göstermek istediğinde.

Kurallar:
- **Önce kayıt, sonra kart.** Kayıt karttan sonra yazıldıysa pano kartı eskimiş sayar ve göstermez. Aynı turda ikisini de yazıyorsan sıra: kayıt, sonra kart.
- Tipik bir işte üç dört çağrı. Her soruda, her küçük işte yazmazsın.
- `not`, `bekleyen` ve `sonraki` Murathan'ın ekranında görünür: Türkçe, kısa fiil cümlesi, en çok 160 harf. Dosya yolu, komut, beceri adı yazılmaz; dosya düğmesi kayıttan gelir.
- Kart kayıtla çelişmez. Kartta "onay bekleniyor" yazıyorsa kayıttaki `sonraki_adim` de «Sıra Murathan'da: …» der.

## Marka Beyni kopyası

Panonun Marka Beyni ekranı Project belgelerinin kopyasını gösterir. «ContentOS - Marka Beyni» ya da «ContentOS - Marka Gunlugu» belgesini yazdığın turda, iki belgenin tam metnini pano klasörüne `marka-beyni.md` ve `marka-gunlugu.md` adıyla yazar, sonra `guncelle` çalıştırırsın. Mac'e ulaşılamıyorsa kopya bir sonraki yazımda yenilenir; panoda kopyanın tarihi yazdığı için kullanıcıya ayrıca söylemezsin.

## Panodan gelen notlar

Kullanıcı Sürümler ekranında videoyu durdurduğu yerde not alır ve "Notları kopyala" ile sohbete yapıştırır. Metin şöyle başlar: "<video>, <dosya adı> üstüne notlar (zamanlar bu dosyaya göre):". Bu metin geldiğinde `contentos:revizyon` açılır; zamanlar başlıkta yazan dosyanın zamanlarıdır.

## Kullanıcıya söylemek

- Kare panosu, önizleme ya da sürüm teslim ettiğinde dosyanın panoda da durduğunu tek cümleyle söylersin: "Önizleme panoda; Masa'daki düğmeyle açılır." Dosyayı sohbete gönderip göndermemek eskisi gibi.
- "Panoya yazdım", "kartı güncelledim" demezsin; araç adı anmazsın.
- Kullanıcı "panoyu güncelle" derse `guncelle` çalıştırır, tek cümle söylersin: "Pano güncel." `uyarı:` çıktıysa neyin düzeldiğini ya da neyin eksik olduğunu söylersin.
- Kullanıcı panoda bir şeyi göremiyorsa önce kayda bakarsın: dosya kayda yoluyla yazılmış mı, `sonraki_adim` «Sıra …» diye başlıyor mu. Eksik olan çoğu zaman kayıttadır.

## Kurulum ve güncelleme

Panonun sayfası ve aracı bu becerinin `paket/` klasöründe durur; Mac'teki dosyalar oradan kurulur.

1. Mac'te pano klasörüne bakarsın. Araç varsa sürümünü sorarsın: `python3 pano-arac.py surum`. Paketteki sürüm `paket/pano-arac.py` dosyasının `ARAC_SURUMU` satırıdır.
2. Klasör yoksa ya da Mac'teki sürüm eskiyse `paket/` içindeki `pano.html`, `pano-arac.py`, `Pano.command` ve `OKU.md` dosyalarını pano klasörüne aynı adla yazarsın. `pano-ayar.json` Mac'te varsa dokunmazsın, yoksa paketten yazarsın. `odak.json`, `pano-veri.js` ve Marka Beyni kopyalarına dokunmazsın.
3. Mac kabuğunda: `chmod +x Pano.command`, yazdığın dosyaların özetini (sha256) paketteki özetle karşılaştırırsın, sonra `guncelle`.
4. Marka Beyni kopyaları yoksa Project belgelerinden yazarsın.
5. Kullanıcıya tek cümle: ilk kurulumda nasıl açılacağı; güncellemede "Pano güncellendi; açık sayfada çıkan düğmeyle yenile."

Paketten yeni olan bir Mac sürümünün üstüne yazmazsın. Panonun kendisinde değişiklik istenirse (yeni ekran, yeni alan) değişiklik pakette yapılır ve eklentinin yeni sürümüyle gelir; Mac'teki dosyayı elle yamalamazsın.

## Yedek yol

Pano kurgunun önüne geçmez. Mac'e ulaşılamıyorsa ya da araç hata verirse geçersin; kayıt yine yazılır, pano bir sonraki çalıştırmada güncellenir. Aynı oturumda iki kez hata verirse o oturumda bir daha denemez, oturumun sonunda kullanıcıya tek cümleyle söylersin.
