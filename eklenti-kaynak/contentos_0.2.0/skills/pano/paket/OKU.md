# Video panosu

ContentOS'un yerel panosu. Videoların durumunu, kimde ne beklediğini, kareleri, sürümleri ve Marka Beyni'ni tek sayfada gösterir. Hiçbir kaydı değiştirmez; yazdığı her şey bu klasörde kalır.

## Açmak
- `Pano.command` dosyasına çift tıkla: sayfa tarayıcıda açılır ve o pencere açık kaldıkça kayıtlar değiştikçe kendiliğinden yenilenir.
- Yalnız bakmak için `pano.html` dosyasına çift tıklamak yeter; veri son yazıldığı haliyle görünür.

## Dosyalar
| Dosya | Ne |
|---|---|
| pano.html | Sayfa |
| pano-arac.py | Kayıtları okuyup `pano-veri.js` dosyasını yazan araç |
| pano-veri.js | Sayfanın okuduğu veri; araç yazar, elle değiştirilmez |
| odak.json | "Şu an" kartı; araç yazar |
| pano-ayar.json | Panonun ayarı: ContentOS düzeninden önce başlamış videoların ek klasörleri |
| marka-beyni.md, marka-gunlugu.md | Project'teki belgelerin kopyası; asılları Project'te |

Sayfanın ve aracın aslı ContentOS eklentisinin pano becerisindedir; buradaki dosyalar oradan kurulur. Sürüm: `python3 pano-arac.py surum`.

## ContentOS için
- Kayıt yazdıktan sonra: `python3 pano-arac.py guncelle`
- "Şu an" kartı (iş başlarken, uzun işte adım değişince, onay beklerken): `python3 pano-arac.py odak --girdi -` ve standart girdiden JSON. Alanlar: `video`, `durum` (basladi, calisiyor, bekliyor, bitti, hata), `adim`, `not`, `bekleyen`, `sonraki`, `kimde`. Kart veriyi de yeniler. Kaldırmak için `odak --video <ad> --sil`.
- Kart yalnız tazeyken görünür: durum kaydı karttan sonra yazıldıysa ya da kart eskidiyse pano kayıttaki son duruma döner. Sıra hep önce kayıt, sonra kart.
- Marka Beyni ya da günlüğü değişince bu klasördeki kopyalar da yenilenir.
- Zaman kodlu notlar tarayıcıda durur; kullanıcı "Notları kopyala" ile sohbete yapıştırır.

## Pano neyi nereden okur
- Kimde olduğu: `sonraki_adim` cümlesinin başından («Sıra Claude'da: …», «Sıra Murathan'da: …»).
- Düğmeler: kayıtta (`sonraki_adim`, notlar, günlük) yoluyla adı geçen ve diskte duran her video ve görsel.
- Kareler: `videolar/<video>/kurgu` içinde adı `kareler` ile başlayan klasörler; pano görselinin adı `_pano` ile başlar.
- Sürümler: `videolar/<video>/surumler` ve kayıttaki `surum_dosyasi`.
- Harita: `kurgu` içindeki `harita*.html`; malzeme listesi `kurgu/malzeme*.md`.
