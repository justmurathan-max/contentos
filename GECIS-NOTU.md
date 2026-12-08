# ContentOS: Code'a geçiş notu

21 Kasım 2026. Bu notu sohbet tarafındaki oturum yazdı: panoyu ve eklenti 0.2.0'ı hazırlayan oturum. Code'da açılan ilk ContentOS oturumu içindir.

Okuma sırası: bu not, sonra `OKU.md`, sonra üzerinde çalışılacak videonun `durum.json` ve `gunluk.md` dosyaları.

Bu not kural koymaz. Kurallar Marka Beyni'nde, videoların durumu kayıtta. Buradaki öneriler Claude'un önerisidir; Murathan'ın söyledikleri tırnak içinde verilmiştir. İş ilerledikçe bu not güncellenmez; biten maddeler kayda ve yol haritasına geçer.

## 1. Murathan ne dedi (21 Kas 2026)

- Panonun ilk hali üstüne: "bunu daha görsel odaklı yapmamız lazım her video için şöyle bir akış lazım. Plugin de böyle bir tasarım yapabiliriz. Her kart açılabilir olabilir." Çizimi: Claude penceresinin üst kısmında, soldan sağa oklarla bağlı beş daire ve sonda bir kare.
- Altı duraklı taslağı gördükten sonra: "bunu direkt code a kuramaz mıyız", ardından "ben artık videoları code tarafından ilerleteceğim o yüzden dedim".

Güncelleme (21 Kas akşamı): duraklar onaylandı, yeniden sorulmaz. Yedi durak: Kesim (kısaltma dahil), Harita, Kareler, Önizleme (açılış dahil), Video, Ses, Yayın; Shorts paralel şerit; malzeme için ayrı şerit yok. Murathan: "1. okey 2. yi ekleme zaten eren gönderiyor bana o tek videoluktu. diğerleri de okey zaten". Kurallar Marka Beyni 1.9'da.

Güncelleme (21 Kas gece): Harita durağı tür tür ilerler, her tür ayrı onaylanır: yapı, haberler, siyah ekran (yer ve cümle), yan metin, alt metin, animasyon, ekran kaydı ve B-roll. Anlık zoom ayrı onaya gelmez, Claude yerleştirir. Murathan, Ajan'daki sırayı hatırlatıp önerilen sıraya: "tamamdır ama zoom a çok da gerek yok sen onu yaparsın bir sürekli olarak geliştiririz zaten". Kurallar Marka Beyni 1.10'da.

## 2. Bugün elde olan

Bu klasörde (ContentOS):

| Yer | Ne |
|---|---|
| `videolar/ajan`, `videolar/kendini-egit` | Video kayıtları: `durum.json`, `gunluk.md`. Durum orada yazar, bu not tekrarlamaz |
| `pano/` | Yerel pano 0.2.0: `pano.html` (sayfa), `pano-arac.py` (kayıtları okuyup `pano-veri.js` yazan araç), `Pano.command` (açıcı), `odak.json` (şu an kartı), `marka-beyni.md` ve `marka-gunlugu.md` (Project belgelerinin 1.5 kopyası) |
| `eklenti-kaynak/contentos/` | Eklentinin 0.3.0 kaynağı (23 Kas; sohbette dosya olarak verildi). 0.2.0'ın kaynağı `eklenti-kaynak/contentos_0.2.0/` |
| `OKU.md` | Klasörün düzeni |

Pano aracı pano klasörünün içinde çalışır ve kayıtları yalnız okur:

- `python3 pano-arac.py guncelle`: veriyi yeniler.
- `python3 pano-arac.py izle --ac`: sayfayı açar, kayıt değiştikçe yeniler (`Pano.command` bunu çalıştırır).
- `python3 pano-arac.py odak --girdi -`: şu an kartını yazar (alanlar JSON); `odak --video <ad> --sil` kaldırır. Ayrıntı eklentinin `pano` becerisinde.
- `python3 pano-arac.py surum`: aracın sürümü.

Komutlar `PYTHONDONTWRITEBYTECODE=1` ile çalıştırılır ki klasöre `__pycache__` düşmesin.

Eklenti: sohbet tarafında kurulu görünen sürüm 0.1.0. 0.2.0 (pano becerisi, çekirdekte pano kuralı, kaydın panoya göre yazım kuralları, Marka Beyni kopyası 1.5) 21 Kas'ta dosya olarak verildi; kurulup kurulmadığı bu not yazılırken bilinmiyordu.

## 3. Bant: ne isteniyor

Sohbetin üstünde duran, her videonun akışını gösteren bir bant. Durağa basınca kartı açılır. Görsel ağırlıklı: yazı az, dairenin içinde o durağın son çıktısı.

Bu, Code'da "mod" denen eklenti parçasıdır. Sohbet tarafında kurulamıyor ve denenemiyor; nasıl kurulacağı Code'daki `plugin-authoring` becerisinde. Bu not yalnız neyin gösterileceğini anlatır.

Murathan'ın gördüğü taslak:

    (Kesim) --> (Harita) --> (Kareler) --> (Önizleme) --> (Video) --> [Yayın]
     hazır       onaylı       SENDE         onaylı         sırada      kilitli

Onaylanan (21 Kas akşamı):

    (Kesim) --> (Harita) --> (Kareler) --> (Önizleme) --> (Video) --> (Ses) --> [Yayın]
    kısaltma     yapı,        tasarım       açılış         1080p,      sözlük,    4K,
    dahil        yerler       yönü          dahil          revizyon    tek tur    künye
    =========================== Shorts (paralel şerit) ===========================

### Duraklar (onaylı, 21 Kas)

| Durak | Hattaki adımlar (`asama`) | Kart açılınca | Çıkış onayı |
|---|---|---|---|
| Kesim | 0 kayıt, 1 ham kesim, 2 kesim önerisi (video uzunsa, haritadan önce) | script üstünde kesimler, kesilmiş video | kesim seçimi |
| Harita | 3 kurgu haritası, tür tür ve her tür ayrı onayla: yapı, haberler, siyah ekran (yer ve cümle), yan metin, alt metin, animasyon, ekran kaydı ve B-roll; videonun dünyası. Anlık zoom ayrı onaya gelmez, Claude yerleştirir | sıradaki türün listesi ve script üstündeki yerleri, malzeme listesi, eksik malzeme | `harita` (tür onayları için kayıtta alan yok; öneri: `onaylar.harita_turleri`) |
| Kareler | 4: tasarım yönü (üç dört yön) ve yeni öğe tiplerinin duran kareleri | kare panoları, tur tur | `stil_karesi` |
| Önizleme | 4 ve 5: sahneler, kamera, kısa önizleme; açılış (ilk ~30 sn) burada karara bağlanır | önizleme videosu, zaman kodlu not | `onizleme` |
| Video | 5 bütün video (1080p), 7 denetim, 8 revizyon turları | sürümler, değişiklik derlemeleri, notlar | görüntü onayı (kayıtta alanı yok) |
| Ses | 6 ses ve müzik: sözlük hazır, tek tur; seçim sayfası yalnız yeni öğe tipleri ve müzik için | seçim sayfası, karışım | ses onayı (kayıtta alanı yok) |
| Yayın | 9 son sürüm (4K, künye) | yayın dosyası, künye | `son_surum` |

Shorts (10) ana akışı beklemeyen paralel şerittir: bandın altında ince bir çizgi, shortlar kendi tarz kodlarıyla.

Altı çizgi Murathan'ın altı onayıdır: kesim seçimi, harita, kareler, önizleme, görüntü, ses. İlk altı durak daire, Yayın kare (çizimindeki gibi); Shorts bandın altında ince paralel şerit.

Ses ayrı durak (Murathan, 21 Kas): sözlük hazır olduğu için tek tur; seçim sayfası yalnız yeni öğe tipleri ve müzik için açılır. Malzeme için ayrı şerit yok.

### Durağın durumu (öneri)

İlerleme durağı kayıttan çıkar:

- `asama` 0, 1, 2: Kesim. 3: Harita.
- 4: `onaylar.stil_karesi` boşsa Kareler, doluysa Önizleme.
- 5: `onaylar.onizleme` boşsa Önizleme, doluysa Video.
- 7, 8: Video. 6: Ses (görüntü onayından sonra). 9: Yayın. 10: Shorts şeridi, ana akışı beklemez.

Görünüm:

- Geçilmiş durak dolu, ilerleme durağı etkin, sonrakiler kesikli ve kilitli.
- Çizgi: onayı verilmişse dolu, verilmemişse kesikli. Kesim seçiminin kayıtta alanı yok; `asama` 3 ya da üstüyse geçilmiş sayılır.
- Sıra insandaysa (Murathan, Berk, Eren) beklenen işin durağı Ateş rengiyle yanar. Bu durak ilerleme durağından geride olabilir: 21 Kas'ta Kendini Eğit'te önizleme onaylıydı ama yazı tipi seçimi için sıra Kareler'deydi.
- Beklenen işin durağı, `sonraki_adim`da ya da şu an kartında adı geçen dosyadan bulunur: `kurgu/kareler...` içindeyse Kareler, harita sayfasıysa Harita, videoysa Önizleme ya da Video (önizleme onayı verilmemişse ya da adında `onizleme` geçiyorsa Önizleme), short ise Yayın. Dosya yoksa ilerleme durağı.
- Claude çalışıyorsa (şu an kartı `basladi` ya da `calisiyor`) ilerleme durağı Sedef rengiyle gösterilir.

Renkler panonun sayfasında tanımlı (`pano.html`, `:root`): zemin `#0f0f10`, yazı `#ECEAE4`, altın `#FBD24F`, kırmızı `#F6213D`, Ateş `#FFC45A` ve halesi `#FF7A1F`. İnsan Ateş, Claude Sedef (beyaz, hafif yanardöner). Başlık yazısı Anybody, gövde Inter.

### Kartlar (öneri)

- Dairenin içi: o durağın son çıktısının küçük görüntüsü (son kare panosu, videonun bir karesi). Çıktı yoksa boş halka.
- Kart: o durağın kareleri ve videoları, tek cümlelik durum, varsa beklenen onay ve kopyalanacak cümle (şu an kartındaki `sonraki`).
- Büyük iş panoda kalır: oynatıcı, kare kare ilerleme, zaman kodlu not, Marka Beyni. Kart panonun ilgili ekranını açabilir: `pano.html#/masa`, `#/harita/<video>`, `#/kareler/<video>`, `#/surumler/<video>`, `#/marka`.
- Çalışılan video (şu an kartı olan, yoksa kaydı en son yazılan) bantta açık durur; öbür videolar tek satıra iner.

## 4. Bant: veri nereden gelir

Bandın kayıtları kendisinin okumasına gerek yok: pano aracı hepsini `pano/pano-veri.js` dosyasına yazıyor (`window.PANO_VERI = {...};`). Video başına alanlar:

- `ad`, `baslik`, `asama`, `asama_adi`, `surum`
- `onaylar[]`: kilitler ve durumları (harita, stil karesi, önizleme, son sürüm)
- `sonraki`: `ozet`, `sade` (dosya yolu ayıklanmış cümle), `dosyalar[]`
- `kim`, `taraf`: sıranın kimde olduğu
- `odak`: şu an kartı, tazeyse
- `kareler[]`: turlar; her turda `panolar[]` ve `kareler[]`
- `surumler[]`: videolar; `tur` (surum ya da degisen), `no`, `sure`, `guncel`, `gunluk`
- `haritalar[]`, `malzeme_listesi`, `acik_malzeme`, `gelen_malzeme`, `shorts[]`, `gunluk[]`

Üst düzeyde: `bekleyenler[]` (kimde ne bekliyor), `marka_beyni`, `uyarilar`, `arac` (sürüm). Dosya adresleri `pano.html`e görelidir.

Öneri: durak hesabı araca eklensin (`duraklar` alanı), pano sayfası ve bant aynı alanı okusun. Böylece aynı mantık iki yerde ayrı yazılmaz. Panonun Masa ekranı da aynı yedi durakla yeniden kurulabilir.

Aracın ve sayfanın aslı eklentide: `eklenti-kaynak/contentos/skills/pano/paket/`. Değişiklik orada yapılır, `ARAC_SURUMU` ve `SAYFA_SURUMU` birlikte artırılır, sonra `pano/` klasörüne kopyalanır. `pano-ayar.json`, `odak.json` ve Marka Beyni kopyalarına kurulumda dokunulmaz.

Sohbet tarafında sayfa başsız tarayıcıda 26 denemeyle sınandı: not alma ve kopyalama, kare ileri ve geri, dosya değiştirme, ışık kutusu, Marka Beyni süzgeci, kartın kendiliğinden yenilenmesi. Deneme betikleri o oturumun bulut alanında kaldı, Mac'te yok. Sayfa Murathan'ın kendi tarayıcısında ve `Pano.command` ile henüz denenmedi.

## 5. Eklentide Code'a göre değişecek yerler

Eklenti sohbet düzenine göre yazıldı: iş bulutta yürür, Mac'e köprüyle ulaşılır, kurallar Project belgesinde durur. Code oturumu Mac'te çalışıyorsa şu yerler artık doğru değil. Yollar `eklenti-kaynak/contentos/` altındadır.

| Dosya | Yer | Neden |
|---|---|---|
| `skills/ana-yonetici/SKILL.md` | Klasör | "Bağlı değilse erişim istersin", "kök klasör istekle verilemiyor": köprüye özgü |
| | Bugünkü motor | "Plan ve grafik çizimi bulutta, birleştirme ve ses karışımı Mac'te": Code'da hepsi Mac'te |
| | Yedek yol | "Mac'e ulaşılamıyor" ve "Project belgesine ulaşılamıyor" maddeleri |
| | Kayıt: üç yer | Marka Beyni'nin yeri (6. bölümdeki karara göre) |
| | Asla | "Mac'te dosya silmezsin": köprüde silme kapalıydı. Code'da silme mümkün; kural korunacaksa "silmeden önce sorarsın" diye yazılır |
| `skills/marka-beyni/SKILL.md` | Nerede durur, Kural yazmak, Sınırlar | Projects aracıyla okuma ve yazma |
| `skills/pano/SKILL.md` | Nerede | "Panoyu sen açamazsın: kabuğun Mac'te uygulama açamaz": Code'da açılabilir |
| | Marka Beyni kopyası, Kurulum | Kopya ve asıl ilişkisi; paketten kurulum yerelde düz kopya |
| | yeni | Bant ve durak alanı |
| `skills/birlestirme/references/mac-calisma-notlari.md` | neredeyse tamamı | 180 sn sınırı, kapalı silme, parçalı dosya gönderimi, bulut diski: köprü ve bulut sınırları. iCloud eşitlemesi ve doğrulama alışkanlıkları geçerli kalır |
| `skills/durum/SKILL.md` | ilk paragraf | "Mac'e ulaşılamıyorsa ... proje belgelerinden" |
| `skills/video-kaydi/SKILL.md` | Kayıt yoksa | "kaydı proje belgelerinden kurarsın" |
| `skills/sahne-kartlari`, `ses-ve-muzik`, `shorts`, `kurgu-haritasi` | araç satırları | Tarif belgeleri Project'te adlarıyla anılıyor; hazır beceriler ve Epidemic bağlantısı (7. bölüm) |
| `skills/pano/paket/OKU.md`, `README.md` | kuralların yeri | "asılları Project'te" |

Durak adları 21 Kas'ta onaylandı: çekirdekteki hat sırası tablosuna durak sütunu eklenir; kayıttaki `asama` 0–10 değişmez. Video ve Ses onayının kayıtta alanı yok; `onaylar`a eklenmesi önerilir.

Eklentinin adı ve becerilerin adları değişmez. Sürüm 0.3.0 olur.

## 6. Marka Beyni nerede duracak (karar Murathan'da)

Bugün asıl, «Video Edit» Project'indeki iki belge: «ContentOS - Marka Beyni» (1.5, 21 Kas) ve «ContentOS - Marka Gunlugu». Kopyaları: `pano/marka-beyni.md` ve `pano/marka-gunlugu.md` (1.5), eklentide `skills/marka-beyni/references/marka-beyni.md` (1.5).

Code oturumu Project belgesini okuyup yazamıyorsa kural değişikliği kaydedilemez. İki yol:

- **A, asıl klasöre gelir:** bu klasörde `marka/marka-beyni.md` ve `marka/marka-gunlugu.md` asıl olur; Project belgeleri ayna kalır. Öneri bu: iş Code'a taşınıyor, tek gerçek işin yapıldığı yerde durmalı.
- **B, asıl Project'te kalır:** Code oturumu kopyadan okur; kural değişikliği için sohbet tarafına gidilir. İki tarafta da çalışılmaya devam edilecekse.

Karar verilene kadar: kural pano klasöründeki kopyadan okunur. Kural değişirse kopyaya yazılmaz; değişiklik videonun günlüğüne "Marka Beyni'ne yazılacak" diye not edilir ve Murathan'a tek cümleyle söylenir. İki ayrı asıl oluşmasın diye.

Aynı soru tarif belgeleri için de geçerli (Marka Beyni 17. bölüm: «Alt Metin Tarifi», «Hareket Dili», «Editorun Kamera Dili», «Ajan Butun Video Kurgusu 26 Ekim» ve öbürleri). Code'dan okunamıyorsa sohbet tarafındaki oturum kopyalarını bu klasöre bırakabilir.

## 7. İlk Code oturumunda bakılacaklar

1. ContentOS becerileri görünüyor mu, hangi sürüm? Görünmüyorsa ya da 0.1.0 ise kaynak `eklenti-kaynak/contentos/` klasöründe.
2. Project belgeleri okunabiliyor mu? Okunamıyorsa 6. bölüm.
3. Hazır sahne becerileri var mı: `siyah-ekran-alinti-karti`, `yan-metin`, `haber-karti`, `video-kurgu-briefi`. Yoksa eklentinin yedek yolu: tarif belgesi ve Mac'teki kit.
4. Epidemic Sound bağlantısı var mı? Yoksa müzik adımı bekler.
5. Mac'te araçlar: python3, ffmpeg ve ffprobe, node. Neon sahne çizimi için gerekenler videoların kodunda yazıyor (Kendini Eğit: `kurgu/kod/kare_neon`, `kurgu/sahneler_v2/ciz_v2.sh`; Ajan: hat klasörü).
6. Aynı videoyu iki taraf aynı anda yürütmez. Sohbet tarafında açık kurgu oturumları olabilir; devralmadan önce kayıt okunur, `guncellendi` tarihine ve günlüğün son bloğuna bakılır.

## 8. Bulutta kalanlar (21 Kas, kayıtlardan)

- **Grafik çizimi:** iki videoda da bulutta yapılıyordu; `motora_cekilecek` listelerinde "Mac'e inecek" diye duruyor. Code'a geçişin asıl işi bu.
- **Kendini Eğit:** kod Mac'te (`kurgu/kod`, `kurgu/sahneler_v2`). Sahne klipleri yalnız bulutta; kayda göre `kurgu/sahneler_v2/ciz_v2.sh` ve iş listeleriyle yeniden çizilir (bulutta 21 dakika sürmüştü).
- **Ajan:** v17 ve kodu Mac'te (hat klasörü, `kaynak-kod/kurgu_rev17.tar`). Girişte kişiyi ayıran model (RobustVideoMatting, 15 MB) yalnız buluttaydı; 4K için yeniden gerekir, indirmek için izin alınır.
- Sohbet oturumlarının bulut alanı kalıcı değil ve oturumlar birbirinin alanını göremiyor. Bulutta kalan bir dosya lazımsa onu üreten sohbetten Mac'e yedeklenmesi istenir.

## 9. Pano (22–23 Kas 2026)
Pano artık işin tek ekranı: İnceleme (Yeni video, Videolar, Shortlar; Ham, Kesim, Harita, Önizleme ve Video, Ses, Tarz ekranları) ve Marka; Bugün ve Üretim aynı gün kaldırıldı (Marka Beyni 1.13). Akşam: Claude'a gidecek sayacı, genel not, soru cevabı, yeni video akışı, shortlar, seslerde hızlı seçim (1.14). Gece: shortlar uzun videonun içinde, ilk ekran Long ve Shorts (1.15–1.16); üst barda Takvim (1.17); Harita ve Kareler ekranları, üst barda Playground (1.18). 23 Kas: oynatıcının altında zaman çizgisi, bütün video parça parça ve ses seçimi (tam, müziksiz, konuşma); shortlarda Kesit ekranı ve Yeni kesit; Yayın ekranında izleyici tutma; Kareler'de alt metin ve siyah ekran canlı (1.19). Ayrıntı ve Claude'un her adımda ne yazacağı: `pano/prototip/OKU.md`. Kural: Marka Beyni 1.11, bölüm 7 ve 14 [K, 22 Kas].
Eklenti 0.3.0'da değişenler (23 Kas'ta aşağıdakilerin hepsi girdi; ayrıca çekirdekte "bir sohbet, bir iş" ve devir notu, Marka Beyni 1.20; yerel pano kaldırıldı, `pano` becerisi claude.ai'deki panoya göre yazıldı; kaynak `eklenti-kaynak/contentos/`):
- `ana-yonetici`: "devam" gelince önce panonun veritabanını okumak (Marka Beyni 1.12; otomatik kontrol yok, Murathan yazınca bakılır).
- `ana-yonetici`: her adım bitince panonun veritabanına durum yazmak (`videolar`); yeni sürümde telefona bildirim; tek kapıya referans niyeti ("şu videodaki şu efekt", link ve saniye, ekran görüntüsü).
- Yeni modül `marka-referansi`: referansı Chrome'da açıp inceleme, tarif, onayla Marka bölümüne ve Marka Beyni'ne ekleme (adımlar OKU.md'de).
- `ham-kesim`: kesim önerisi panonun Kesim ekranında, tek tıkla aç kapa; "etkileşim yok" satırı eski.
- `ses-ve-muzik`: seçim panonun Ses ekranında; editör paketinin sesleri panoya konmaz.
- `revizyon`: her not belgesine durum yazmak (yapıldı ve yeni zamanı, yapılmadı ve nedeni, soru).
- `yeni-video`: panonun `yeni` koleksiyonundan kayıt açmak; Ham durağı (dosyaların yeri, ayrı mikrofon, script, renk) panodaki formdan gelir, Claude dosya kontrolünü `duraklar.ham`a yazar (OKU.md, adım 6). Marka Beyni 1.14.
- `shorts`: tarz önerisini panoya yazmak (`duraklar.tarz.oneri`, `neden`), seçimi `tarz` ve onayı `onaylar/<short>__tarz__oneri1`den okumak; short durakları Kesit, Tarz, Pilot, Short. Shortlar uzun videonun pipeline'ında durur: her short belgesinde `ana` (uzun videonun id'si) olur (OKU.md, adım 7 ve 8; Marka Beyni 1.15).
- `ana-yonetici`: "devam"da `tarz`, `yeni` ve soru cevapları (`yanitZaman`) da okunur; iş bitince `pano/kontrol` `{son, ozet}`.
- `revizyon`: genel not (`genel: true`, saniyesiz) ve soru-cevap akışı (`yanit`, `konusma`).
- `ses-ve-muzik`: hızlı seçim aynı `ses` belgelerini yazar; ayrı iş yok.
- Takvim (Marka Beyni 1.17): `ana-yonetici` "devam"da `takvim` koleksiyonunu da okur, `durum.json`'a `takvim` alanını yazar, yayın günü yaklaşan ama hazır olmayan işi öne alır (OKU.md, adım 9); `denetim-ve-teslim` Yayın durağında yayın gününü takvimden okur.
- Kareler (1.18): `sahne-kartlari` ve `revizyon` panonun `sahne` koleksiyonundaki değişikliği uygular: neon sahnede `kod/sahne_uygula.py` ve panonun sahne motoru kopyasıyla çizim (`ciz_anim.js`, `spec.metin` → `METIN`), kit sahnesinde kendi kiti; sonra yeni sürüm (OKU.md, adım 10). Yeni videonun sahneleri çizilince `kod/sahne_kur.py` panonun motor kopyasını, duran kareleri ve `kareler` verisini kurar.
- Harita (1.18): `kurgu-haritasi` haritayı panoya script üstünde yazar: harita dosyası ve kelime zamanları `haritaMetin`e (`veri_kur.py`); öğeye bağlı not (`oge`) revizyona gider (OKU.md, adım 11).
- Playground (1.18): `ana-yonetici` "devam"da `deneme` ve `denemeNot`u da okur, sonucu `denemeSonuc`a yazar; "Markaya ekle" Marka akışına gider (OKU.md, adım 12). Ayrı modül olabilir.
- Canlı veritabanı tabanın üstüne yazar: `veri_kur.py`'de tipi değişen durak `videolar/<id>` belgesinde de değiştirilir (22 Kas, `kendini-egit` haritası).
- Zaman çizgisi ve ses (1.19): `birlestirme` her sürümde kurgu planından panonun zaman çizgisini (`serit`; `veri_kur.py`'deki `serit_ke`, `serit_ajan` gibi) ve uzun sürümü 180 sn'lik parçalarla (`parcalar`, `toplam`) panoya koyar; `ses-ve-muzik` sesi tam, müziksiz ve konuşma olarak verir (`dinle`). Müzik katmanı ayrı dosya olarak saklanırsa panoda tek başına da dinlenir (Ajan'da yoktu).
- Kesit (1.19): `shorts` kesiti panonun Kesit ekranından okur (`kesit/<short>`; yeni kesit `kesit/<ana>__k<zaman>` yeni short açar); yeni videoda ana videonun 9:16 vekilini (`vekil916`) ve dökümünü (`dokum`) panoya koyar (OKU.md, adım 13).
- Yayın (1.19): `denetim-ve-teslim` ya da yeni bir `yayin-sonrasi` modülü yayından birkaç gün sonra izleyici tutma verisini okur, `tutma/<video>` yazar, dersleri Marka akışına verir (OKU.md, adım 14). Verinin yolu açık soru (Marka Beyni 16, madde 4).
- Kit sahneleri (1.19): `sahne-kartlari` alt metin ve siyah ekranı Kareler'de canlı sayfayla açar (`sahne/kit/`), değişikliği kitin kendi betiğiyle çizer (OKU.md, adım 15). Yan metin, haber kartı ve dâhiler için canlı sayfa henüz yok.
- Playground (23 Kas, eklenti 0.3.0'dan sonra): bilgisayardan büyük video; aralık seçilir, 720p kopyası yüklenir (`yama_pgvideo.py`, OKU.md). Eklentideki `pano/references/OKU.md` kopyası bunu bilmiyor; bir sonraki sürümde yenilenir.
- Marka Beyni 23,4 KB (1.20; pano satırı OKU.md'ye taşındı), hedefin hâlâ üstünde: 20 KB için ses sözlüğü ve sahne tablosu gibi uzun satırlar tarif belgelerine taşınabilir; Murathan'a sorulmadı. Mac'teki `marka/` kopyaları 1.5'te; asıl Project'teki belgeler.

- 2026-11-27: sunum klasörünün tek kopyası «Claude Video Edit/sunum». Ev klasöründeki kopya silindi; yerinde ona giden kısayol var (~/sunum → Claude Video Edit/sunum). CapCut 1127 taslağı ve 15-dakika, 7-yapay-zeka-isi betikleri bu yoldan okuyor.
