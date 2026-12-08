# Birleştirme motoru

Harita motorunun planını (`kurgu/plan.json`) videoya çizer: Berk şeritleri kamera eğrisiyle (çok yavaş itme, haritada onaylanan
cümlelerde anlık zoom), sahne klipleri, alt metin katmanları ve ses. Sahne (sunum) videolarında planın açı izini de çizer: kameralar
arası geçiş, split (Berk solda, slayt sağda) ve tam ekran slayt. Önizleme, bütün video (1080p) ve son sürüm (4K) buradan çıkar.

## Komutlar

```
python3 birlestir.py durum VIDEO [--4k]            tarif: eksik sahneler, uyarılar, hazır parçalar
python3 birlestir.py onizleme VIDEO [--kesit A,B]   kısa önizleme (varsayılan ilk 2 dk; A, B saniye)
python3 birlestir.py video VIDEO                    bütün video, 1080p
python3 birlestir.py dortk VIDEO                    son sürüm, 4K (1080p onaylandıktan sonra)
```

`--yer-tutucu`: klibi henüz olmayan sahnenin yerine koyu bir kart koyar (tür, ad, haritadaki tarif, süre); alt metni olmayan katmanı
atlar. Akış bunu kullanmaz: akışta önizleme bütün sahneler gelince çizilir. `--sure SN`: Mac kabuğunda (VM) çağrı başına süre;
iş kaldığı yerden sürer. Akışta önizleme ve bütün video makinenin adımıdır (`akis.py calis`).

## Girdiler

- `kurgu/plan.json` (harita motoru): sıra (Berk ve tam ekran parçaları, çıkış karesiyle), anlık zoom aralıkları, alt metin katmanları,
  kaynağın kesim yerleri. Sahne videosunda ayrıca: sıradaki `berk` parçasının kamerası (`kam`), `split` ve `slayt` parçaları,
  `slaytlar` (slayt izi: giriş karesi, dosya, geçiş türü), `kamera` (varsayılan kamera), `izle`.
- Berk'in kaynağı: Murathan'ın renkli dosyası (akış kaydı ya da kesilmiş dosyanın klasöründe adında kamera etiketi ve «renkli» geçen
  dosya), yoksa ham kesimin kesilmiş videosu. Çok kameralı videoda her kameranın kendi dosyası. Kesilmiş videoyla aynı sürede olmalı;
  kare hızı farklı olabilir (aşağıda).
- Sahne klipleri `kurgu/sahneler/<id>.mp4` (4K için `<id>_4K.mp4`), alt metin katmanları `kurgu/katmanlar/<id>.webm` (VP9, saydam;
  4K için `<id>_4K.webm`). Klip planın kare sayısında olmalı: 3 kareye kadar kısası son kareyle uzatılır, uzunu kesilir.
- Slaytlar `kurgu/slaytlar/` (sunumun her durumu bir görsel; 16:9).
- Ses: ham kesimin kesilmiş sesi (`<ad> - kesilmiş ses.wav`); ses motoru gelince karışım.

`kurgu/birlestir_ayar.json` (hepsi isteğe bağlı): `kaynak`, `ses`, `ses_kazanc_db` (boşsa ölçülür, hedef −14 LUFS), `ses_sinir`
(0,79), `kamera` {px, py, z0, zoom}, `dosyalar` {id: yol}, `suzgec` {id: ffmpeg süzgeci; ör. kitin luma kayması için
`lutyuv=y=val+1`}, `zoom_ekle`, `zoom_kaldir`, `onizleme` [a, b] sn, `bolum_sn` (60), `parca_sn` (10). Çok kameralı videoda:
`kaynaklar` {kamera: yol}, `kameralar` {kamera: {z0, …}} (o kameranın şerit ayarı), `split` {`oran` (0,40), kamera: {`z`, `yuz_y`}}.

## Kurallar (koddan)

- Kamera «Editörün Kamera Dili» itme modu, Kendini Eğit ilk 5 dk'yla birebir (`ortak/kamera.py`): her şerit geniş başlar,
  z = z0·(1 + 0,12·tanh(0,004·e/0,12)); anlık zoom ×1,22; sabit nokta (0,52; 0,37). Şerit kesimlerde sıfırlanmaz.
- Anlık zoomun sınırı bir kesime ya da şeridin sonuna 12 kareden yakınsa oraya taşınır; tam ekrandan 1 sn'den önce giren,
  alt metinle çakışan zoom ve 12 kareden kısa Berk uyarı olarak `kurgu/birlestir_denetim.txt`'ye yazılır.
- 4K'da 1080p klip büyütülmez: sahnenin 4K kopyası yoksa çizim durur ve hangisi olduğu yazılır.
- Yan metin kiti Berk'in kadrajını devralır: devraldığı ölçek ve konum denetim dosyasında (`ortak/kamera.py` → `devir`).

## Sahne videosu: dört açı (27 Kasım)

Açılar haritanın taslağında yazılır (`harita/OKU.md`): kamera adı (Berk tam ekran, o kameradan), `split`, `slayt`.

- **Kamera şeridi** (`berk`, `kam`): o kameranın kaynağından, aynı kamera eğrisiyle. Açı izli planda sabit nokta (yakınlaşmanın
  merkezi) yüzün o şeritteki ortanca yeridir; her açı girişinde şerit yeniden genişten başlar.
- **Split** (`split`, `kam`, `z`): Berk'in sütunu solda (genişliğin %40'ı, keskin kenar), slayt sağda. Sütunun kadrajı Berk'in yüzünü
  izler: yüz yatayda ortada, dikeyde üstten %30'da (`yuz_y`); `z` = 1 kaynağın bütün yüksekliği, büyüdükçe yakın. Kadraj kaynağın
  dışına taşmaz (Berk kadrajın kenarına yürürse yüz sütunun kenarına kayar). 7 beceride yan kamera z 1,15, ön kamera z 2,0 (4K'dan
  bire bir piksel). Masterclass yerleşiminin (duzen2.py, 22 Kasım) genel hali: `duzen.py`.
- **Slayt** (`slayt`): slayt bütün kareyi kaplar.
- **Yan kadraj** (`yank`, `kam`): yan metin için Berk'in kadrajı (27 Kasım, kurgu örnekleri). Berk yüz iziyle sağa alınır: yüz karenin
  yatayda %69'unda, dikeyde %35'inde (`fx`, `fy`); `z` yakınlık (varsayılan 1,8; 1'in altı hata). Sol taraf kararır: `sol` 0,62 ve
  Ajan'ın eğrisi; `sol_duz` [a, b] verilirse genişliğin a'sına kadar düz, b'de biter (aydınlık zeminde; 7 beceride 0,80 ve
  [0,38; 0,62]). Aynı kameranın komşu şeridinden yumuşak girer, o şeride yumuşak döner: `giris` 1,8 sn eğri [0,19; 0,07], `cikis`
  2,0 sn eğri [0,31; 0,13] (cubic-bezier(x1, 0, x2, 1)); 0 yazılırsa sert. Komşusu başka kamera ya da tam ekransa giriş ve çıkış
  serttir. Metin (liste, panel) saydam katmandır: `kurgu/katmanlar/<id>.webm`, parçanın kare sayısında, karenin tamamına biner;
  katman yoksa parça boş çizilir ve uyarı yazılır. İçerideki kesim birleşimi düz kalır (kadraj yüzü izlemeyi sürdürür). 7 beceride
  liste ön kamerada (z 2,2: yan kamerada Berk kadrajın solunda duruyor, sağa alınamıyor), cümle yan kamerada (z 1,8, kitin girişi:
  2,367 sn, eğri [0,45; 0,10], `sol` 0: paneli kit çiziyor).
- **Slayt izi**: slayt görünsün görünmesin sürer. Split'te slayt alanın genişliğine oturur (1080p'de 1152x648); üstte ve altta
  kalan boşluk slaydın ilk ve son satırıyla dolar. Geçişler: A2 yeni slayt (kesme + 1,03 → 1 oturma, 0,35 sn), B2 aynı slaydın
  sonraki adımı (yumuşak beliriş, 0,20 sn), B3 ekleme (14 px aşağıdan), A3 çapraz geçiş (0,50 sn), boş: kesme.
- **Yüz izi** (`iz.py`): YuNet (`ortak/model/yunet.onnx`), kaynak 960x540'a küçültülüp her 5 plan karesinde bir bakılır; sonuç
  `kurgu/birlestir_is/iz_<kamera>.json`'da birikir. Yüz bir önceki yerine en yakın adaydır (perdedeki fotoğraf başka yüz
  sayılmasın); çekim içinde yol 0,7 sn'lik yumuşatmadan geçer, kesim birleşiminde sıçrar.
- **Başka kare hızındaki kaynak**: CapCut 29,97'lik kesilmiş videoyu 60 kare/sn dışa aktarıyor (HEVC 10 bit). Plan 29,97'de kalır;
  her plan karesi m kaynakta floor((m + 0,5)·oran). kareden alınır (oran = kaynağın hızı / planın hızı = 2,002). Ölçüm: CapCut'ta
  kaynağın n. karesi planın round(n / oran). karesi (m = 452 → 904, 905; m = 500 → 1000, 1001, 1002).
- **Okuyucu ilk kareyi aramayla değil karenin zamanıyla seçer** (`berk.ilk_kare`): ffmpeg aramayı yarım saniye erken yapar,
  `select='gte(t, …)'` ilk kareyi seçer. Sebep: açık GOP'lu HEVC'de bir anahtar kareden 1-2 kare öncesine yapılan arama o anahtar
  kareye düşüyor, aradaki kareler gelmiyor; parça bir kare kayıyor (27 Kasım, 7 beceri ön kamera, 4955. kare).
- Ön kameradaki perdeye slayt konmaz (Murathan, 27 Kasım: «şimdilik koyma»); görüntü çekildiği gibi kalır.
- **Katmanın yeri kare sayısıyla verilir** (27 Kasım): katman yarım kare öne alınır, sonuna bir kopya kare eklenir
  (`bolum_tarifi`). Sebep: bindirme, katmanın o ana kadar gelmiş son karesini gösterir ve katman bitince hemen bırakır; eski süzgeç
  (PTS + başlangıç / kare hızı) 29,97'de katmanı videonun karesinden bir milisaniyenin kesri kadar önce ya da sonra düşürüyordu
  (webm zamanı milisaniyeye, concat mikrosaniyeye yuvarlar; setpts kesirli sonucu aşağı keser). Sonra düşünce katman yer yer bir kare
  geç görünüyor (bir kare yinelenip biri atlanıyor), önce düşünce son karesi hiç görünmüyordu. 25 karede sonuç eskisiyle aynıdır.
  Deneme: `hiza_dene.py KLASOR [pay payda]` (sıra numaralı katman, motorun bölümü gibi kurulmuş video; her karede hangi katman
  karesinin göründüğünü okur).

## İş nasıl yürür

1. Yüz izi (gerekiyorsa): split ve yan kadraj parçaları, açı izli plandaki Berk şeritleri için (yan kadrajın yumuşak giriş ya da
   çıkış yaptığı aynı kameralı komşu şerit dahil).
2. Çizilen parçalar (≤10 sn): Berk şeridi, split, slayt ve yan kadraj; kaynaktan kare kare, alt piksel hassasiyetiyle; 4K'dan 1080p'de iki kat
   örnekleme ve alan ortalaması. `kurgu/birlestir_is/parca_<1080p|4K>/`.
3. Bölümler (60 sn): parçalar, klipler ve katmanlar son kalitede (x264, 1080p crf 20, 4K crf 18). `bolum_<1080p|4K>/`.
4. Sürüm: bölümler akış kopyasıyla art arda, ses (kazanç, sınırlayıcı, 20 ms yumuşatma, AAC 192k) eklenir. Kare sayısı, süreler,
   LUFS ve gerçek tepe doğrulanır.

Her parçanın ve bölümün parmak izi tutulur: değişmeyen parça ve bölüm yeniden çizilmez (önizlemenin bölümleri bütün videoda da
kullanılır). Çıktı `surumler/` içinde: `onizleme_<konu>_<tarih>.mp4`, `<Ad>_<tarih>_v<no>_<1080p|4K>.mp4`; eski sürümün üstüne
yazılmaz. Kayıt `kurgu/birlestir_is/kayit.json`; bütün video ve 4K `durum.json`'da `surum` ve `surum_dosyasi`na yazılır.

## Doğrulama

26 Kasım:
- Berk şeridi: Kendini Eğit `berk_serit2.py` ile aynı girdide çıktı dosyası bayt bayt aynı (4K'dan 1080p, anlık zoomlu).
- Kadraj geometrisi: işaret kareleriyle ölçüldü, sapma 0,07 pikselin altında (1080p ve 4K).
- Alt metin katmanı planın karelerinde giriyor ve çıkıyor; sahne, yer tutucu, eksik kare uzatma, kaldığı yerden sürme denendi.

27 Kasım (dört açı; 7 beceri ilk 91 sn, `surumler/onizleme_ilk91sn_2026-11-27.mp4`):
- Tek kameralı yol değişmedi: aynı girdide Berk şeridi yine bayt bayt aynı; deneme projesinde parça, bölüm ve sürüm parmakları aynı.
- Kare eşlemesi: yedi kesim birleşiminde (421, 1010, 1085, 1377, 1899, 2487, 2731), iki kamerada, renkli dosyadan okunan kareler
  kesilmiş dosyanın aynı kareleri (25'te 25); sahne değişimi iki dosyada aynı karede; ortadan başlatılan okuyucu aynı kareyi veriyor.
- Çıktıda 19 açı değişiminin ve kesimin hepsi planın karesinde; yinelenen kare yok (renkli ve kesilmiş dosyanın ardışık kare
  farkları arasındaki korelasyon 0,98 ve üstü).
- Split sütununda yüz 400 örnek karenin hepsinde bulundu; ortalama yeri sütunun ortasından 2-4 piksel, üstten %30 (hedef %30);
  Berk yürürken yüz sütunun içinde en çok 100 piksel kadar geziyor (kadraj yumuşak izliyor).

27 Kasım (kurgu örnekleri; 7 beceri ilk 91 sn, `surumler/onizleme_ilk91sn_2026-11-27_d.mp4`: iki alt metin, yan metin liste, yan metin
cümle):
- Katman hizası: `hiza_dene.py`, VM'de ffmpeg 4.4.2 ve bulutta 6.1.1: yeni süzgeç 29,97'de ve 25'te 11 denemenin 11'inde her kareyi
  yerinde gösteriyor (30, 23,976, 50 ve 59,94'te de); eski süzgeç 29,97'de 11'in hiçbirinde, 25'te hepsinde. 25 karelik deneme
  videosunda süzgecin çıktısı (kodlamadan önce) eskisiyle kare kare aynı; videonun ve bölümlerin parmağı değişmedi.
- Çıktıda dört katman yerinde: kaymasız, bir kare geç ve bir kare erken kurulan başvuru birleştirmeleriyle karşılaştırıldı; katmanın
  hareket ettiği karelerin hepsi kaymasıza en yakın (alt1 60, alt2 67/68, liste 55, cümle 321 kare); son kareler katmanlı.
- 12 açı değişimi planın karesinde; tam ekran slaytlar dışında yinelenen kare yok; ses dört açı önizlemesiyle bire bir aynı.
- Yan kadraj: iki parçada da kadraj kaynağın içinde (liste ön kamera z 2,2; cümle yan kamera z 1,8); yumuşak giriş komşu şeridin
  son karesinden sürüyor (birleşimde kare farkı çevresindeki karelerle aynı düzeyde).

## Bilinenler

- Ses sınırlayıcısı (alimiter, attack 5 ms) sesi 239 örnek (5 ms) geciktiriyordu; 4 Aralık 2026'dan beri telafi ediliyor (aralık 239 örnek uzun okunur, sınırlayıcıdan sonra baştan atılır). Ölçüm: kaynakla kayma 0 örnek. Daha önceki önizlemelerde ses 5 ms geride.
- Tek kameralı videoların eski parçaları yeniden çizilmez (parmak aynı). Kaynağı HEVC olan eski bir videoda parça başlarında bir
  karelik kayma şüphesi olursa parça klasörü kenara alınıp yeniden çizilir.
- Renkli dosya ile kesilmiş dosyanın hizasını kesim birleşimlerinde sınayan betik videonun `kurgu/kod/mac` klasöründe (esle2.py,
  yinele.py); motora komut olarak çekilecek.
- Yan kadraj kaynağı büyütür: 4K kaynaktan z 1,8–2,2, 1080p'de en çok 1,1 kat (denetim dosyasında uyarı), 4K son sürümde 1,8–2,2
  kat; görüntü yumuşar. 4K'da yan metin kullanılacaksa daha az yakınlaşma ya da 1080p teslim konuşulmalı.
- Tek karelik parça: concat tek kareli parçanın süresini bilemez, sonraki parça üstüne biner (hiza denemesinde görüldü). Parça
  bölünürken (10 sn ve bölüm sınırı) tek kare kalabilir; bölümün kare sayımı bunu yakalar ve çizim durur. Bölme tek kare bırakmayacak
  biçimde düzeltilecek.
- Kodlama bayt bayt yinelenmez (x264, VBV ve çok iş parçacığı): aynı girdinin iki kodlaması farklı bayt verir. Karşılaştırma
  süzgecin çıktısıyla (framemd5) ya da çözülmüş karelerle yapılır.
- Yan metin cümlesinin katmanı kitten gelir (videonun `kurgu/kod` klasöründe yeni_2997.py ve yan_katman.py); alt metin ve liste
  katmanlarının çizim işi de videoya özel (katman_isleri.py, ciz_fps.js). Motora çekilecek.

Gerekenler: ffmpeg (libvpx ile), Python'da numpy, opencv-python-headless, pillow (Kurulum kurar).

## 27 Kasım gecesi: 4K bölüm belleği, hızlı birleştirme, liste süresi

Üç değişiklik (7 beceri, bütün videonun 4K önizlemesi çizilirken). Önceki kodlar `motor/_yedek/2026-11-27-4k-bolum-bellek-oncesi` ve
`motor/_yedek/2026-11-27-liste-suresi-oncesi` klasörlerinde.

- **4K bölümde tek girdi** (`bolum_tarifi`): 4K'da art arda gelen çizilmiş parçalar bölüme ayrı ayrı girdi olarak değil, tek bir concat
  listesiyle girer. Neden: 11 ayrı 4K girdiyle ffmpeg 3 GB belleği aşıp öldürülüyordu (4 GB'lık makine). Doğrulama: 0–599 bölümünün
  çözülmüş kareleri eski yolla aynı (framemd5 toplamı aynı); 1080p'de yol değişmedi (bölüm parmağı aynı).
- **Hızlı birleştirme** (`--hizli`; `onizleme` ve `dortk --kesit`): bölümler yeniden kodlanmaz, çizilmiş parçalar akış kopyasıyla art
  arda konur. Yalnız önizlemede, yalnız klipsiz ve katmansız aralıkta; son sürüm (`video`, `dortk`) bölüm kodlamasıyla çizilir. Görüntü
  parçaların ara kalitesindedir (veryfast, 4K'da crf 16); dosya boyutu bölümlü yola yakın (ilk 20 sn: 35,2 MB, bölümlü 36,4 MB; 18:43'lük
  bütün video 1,86 GB). Koşul: parçaların parametre kümeleri (SPS/PPS) aynı olmalı; motorun kendi parçalarında aynı (189 parçada
  ölçüldü). Kayıtta `hizli: true`.
  Durum: `calis` içindeki dal parça listesini kurdu ve son adıma kadar yürüdü; son adım 27 Kasım akşamı bu makinede tamamlanamadı
  (aşağıda). Bütün video `videolar/7-beceri/kurgu/kod/mac/dortk_son_2026-11-27/son_elle2.py` ile aynı liste ve aynı doğrulamayla
  birleştirildi. `birlestir_son` hızlı yolun parçalarıyla ayrıca denendi (0–599: 599 kare, bütün PTS adımları 1001). Dal `calis`
  içinden baştan sona henüz çalışmadı; ilk hızlı önizlemede kayda bakılacak.
- **Listede kesin süre** (`birlestir_son`): concat listesine her bölümün süresi yazılır (kare × FD/FN sn, birikimli yuvarlama). Süre
  yazılmazsa concat onu dosyanın başlığından alır; başlıktaki süre ms'ye yukarı yuvarlı olduğu için her sınırda 1 ms'ye kadar gecikme
  birikir ve görüntü sesin gerisine düşer. Ölçülen: hızlı yolda 189 parçanın 142 sınırında 1–29 birim (1/30000 sn), toplam 72 ms;
  bölümlü yolda üç bölümün iki sınırında 22'şer birim (1,5 ms). Yamadan sonra iki yolda da bütün PTS adımları 1001, görüntü ve ses
  süresi eşit. Bugüne kadarki önizlemeler eski işlevle çizildi (en çok birkaç ms; yeniden çizmek gerekmez).

Bu geceden öğrenilenler:

- Çalışma alanı (Mac'teki sanal makine: 4 çekirdek, 4 GB, takas yok) bütün Claude sohbetleri için ortaktır. İçinde başka bir ağır iş
  çalışırken 4K bölüm kodlaması 20 kare/sn'den 4–6'ya, klasöre yazma 240 MB/sn'den 7–15 MB/sn'ye, okuma 1 MB/sn'ye düştü; çağrılar
  süreye sığmadı, Mac dondu, çalışma alanı en az iki kez yeniden başladı. Alan boşken aynı adımlar: parçaların listeden birleştirilmesi
  11 sn, 1,86 GB'ın klasöre kopyası 8 sn. Ağır çizimden önce `uptime` ve `top` ile alanın boş olduğuna bakılır; doluysa beklenir.
- Çalışma alanı yeniden başlayınca `/tmp` boşalır: uzun işin ilerlemesi klasörde tutulur.
- 180 sn'yi aşan çağrı çalışma alanını dakikalarca kilitler: her çağrı kendi içinde süre sınırıyla (en çok 120 sn) yürür.
- Tam videoda ses −15,0 LUFS çıktı (hedef −14; kazanç +7,2 dB, sınırlayıcı −4,8 dBTP'de kesiyor). Ses durağında bakılacak.

## 30 Kasım: kaynak kaydırma

Ayar `kaynak_kaydirma {kamera: {kare, dosya_kare}}`: o kameranın kaynağının ilk `kare` karesi atlanır, plan karesi 0 kaynağın `kare`. karesine
düşer (`berk.kaydir`: kare zamanı `bas` kayar, kare sayısı azalır; okuma ve yüz izi zamanı oradan sayar). `dosya_kare` kaynağın toplam kare
sayısıdır; tutmazsa (dosya değişmiş) tarif hata verir. Parmak `+kare` ekiyle değişir (eski iz ve parçalar karışmaz). İlk kullanım: 7 Yapay
Zekâ İşi'nin yan renkli dosyası kesilmiş videonun iki katı uzun (197010 kare), doğru görüntü 98505. kareden sonra. Yedek: `_yedek/2026-11-30-kaynak-kaydirma-oncesi`.

## Yalnız ses değişimi (5 Ara 2026)

`python3 motor/birlestirme/birlestir.py sesdegis <id> --eski-ses <son 4K'nın sesi> --sure 165`: son 4K'nın görüntüsü akış kopyasıyla alınır, ses `birlestir_ayar.json`daki güncel `ses`ten kurulur, bir sonraki sürüm numarasıyla yeni 4K yazılır; eski sürüm yerinde kalır. Önce ayar dosyasının yedeği alınır ve `ses` yeni karışıma çevrilir. Görüntünün tarifi son 4K'dan beri değişmişse ya da `--eski-ses` o 4K'nın sesi değilse durur (tarif parmağı denetimi). Uzun dosyada adım adım sürer; yeniden çağır (yarım iş `kurgu/birlestir_is/ses_degis.json`).

Ses kodlaması AAC 192k, yoğunluk stereosu ve gürültü yerleştirme kapalı (`-aac_is 0 -aac_pns 0`): tek kanallı konuşmanın üstünde stereo müzik varken parlak seslerde gerçek tepeyi 2,4 dB taşırıyordu (15 dakika demo görüşmesi).

## Zaman çizgisi: kapsam ve ekleme (5 Ara 2026)

Ayar `kapsam: [a, b]` videoyu planın a. karesinde başlatır, b. karesinde bitirir. Ayar `eklemeler: [{id, kare, sure, slayt, gecis}]` planın
`kare`sinde `sure` karelik görüntüyü araya koyar: `slayt` verilirse tam ekran slayt (dosya `kurgu/slaytlar`da, motorun tam ekran slaydıyla
çizilir; `gecis` slaydın girişi, `duzen.TUR`: A2 kesme + yumuşak oturma), verilmezse klip `kurgu/sahneler/<id>.mp4` (4K'da `<id>_4K.mp4`).
Böyle videoda sürümün kare sayısı (`T['N']`), `--kesit` saniyeleri, kayıttaki `kesit` ve ses çıkışın zamanındadır; planın kare sayısı
`T['N_kaynak']`. Ayardaki `ses` zaman çizgisine göre kurulmuş karışım olmalı (ekleme sesi araya girmiş, kapsamın dışı atılmış).

Çizim: çıkışın aralığı kaynak parçalarına ve eklemelere bölünür (`zaman_parcalari`). Kaynak parçaları planın karelerinde çizilir; parça ve
bölüm önbelleği öbür çizimlerle ortaktır (bölüm ızgarası planın karesinden). Ekleme kendi bölüm ızgarasında, bölümlerle aynı kodlamayla
`bolum_<cz>/e_<id>_<a>_<b>.mp4` olur; hepsi akış kopyasıyla art arda konur. Tarif parmağına zaman çizgisi girer; zaman çizgisi olmayan
videonun parmağı ve çizimi değişmedi. Hızlı birleştirme zaman çizgili videoda yok.

Eklemeyle aynı karede planda bir slayt giriyorsa girişi eklemeye verilir (`gecis`), planda o slayt kesmeyle girer: yoksa ekleme bitince
slaydın girişi yeniden oynar. İlk kullanım: 15 Dakika (sunum), «Bana 19 dakikanızı ayırın»dan başlar (kapsam 588. kare), demo görüşmesi
24565. karede araya girer (1893 kare, s153_v2 slaydı, A2). Yedek: `birlestir_onceki_2026-12-05_zaman.py`.

## 4K bölüm dilimleri (5 Ara 2026)

Mac'teki çalışma alanı başka işlerle yüklüyken 60 saniyelik 4K bölümün kodlaması 160 sn'yi geçti; çağrı süreye sığmayınca yarıda kesildi ve
bölüm hiç bitmedi (15 Dakika 4K). Tahmini kodlama süresi `DILIM_SN`'yi (90 sn) aşan 4K bölüm ve ekleme artık dilimlerle kodlanır
(`dilimli_kodla`): her dilim aynı süzgeç çizgesiyle, çıkışta `trim` ile ayrı dosyaya (`b_…mp4.dNN.mp4`) kodlanır, yarıda kalan iş kaldığı
dilimden sürer (`b_…mp4.dilim.json`: dilim boyu ve bitenler), dilimler akış kopyasıyla bölüm dosyasında birleşir. Bölümün adı ve parmağı
değişmez, önceki bölümler geçerli kalır; 1080p'de dilim kullanılmaz. Dilim boyu ölçülen hızla yaklaşık 60 sn'lik iş. Eklemenin slayt ara dosyası
parmağıyla saklanır (`parca_4K/e_…mp4.json`). Yedek: `birlestir_onceki_2026-12-05_dilim.py`.
