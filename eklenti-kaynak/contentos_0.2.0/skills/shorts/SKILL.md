---
name: shorts
description: "Uzun videodan dikey short çıkarır: kesit seçimi, tarz tablosu, tarzın profili, pilot ve tam short, ölü alanlar, ses, dosya düzeni. Kullanıcı \"shorts çıkar\", \"bu kesitten short yap\", \"tarz 1 ile yap\", \"reels\", \"shorts listesi\", \"şu short'u bitir\" dediğinde açılır."
---

# Shorts

Bu oturumda açılmadıysa önce `contentos:ana-yonetici` becerisini açarsın. Marka Beyni'nin 13 ve 15. bölümlerini ve «Shorts Tarzlari - Genel» belgesini okursun. Uzun form kuralları shorts'a kendiliğinden uygulanmaz; bir tarz uzun formdan bir öğe alacaksa kendi stil kitabında adıyla yazar.

## Değişmeyenler

- Dikey 9:16; yatay kurgu yok. Instagram, TikTok, Reels.
- Üç tarz var. Her short tek tarzla kurgulanır; tarzlar birbirine karışmaz.
  - **Tarz 1, Reklam Dili:** FounderOS reklamlarının stili. Stil kitabı «Shorts Tarz 1 - Reklam Dili».
  - **Tarz 2, Split screen:** üstte motion paneli, altta Berk.
  - **Tarz 3, hook'ta Berk, sonra akan motion:** Berk yalnız girişte görünür.
- Bir tarzın bütün ayarı (yazı, renk, altyazı yeri, kadraj, grafik, ses) yalnız o tarzın `tarz_profili.json` dosyasında ve stil kitabındadır; başka tarza kopyalanmaz.
- Ölü alanlar boş kalır: üst y < 288, alt y > 1740, sol x < 90, sağ sütun (y > 800'de x > 900). Platformun düğmeleri oradadır.
- Berk'in arkasındaki oda koyu ve bulanık; yüz hafifçe beyazlatılır.
- Halka ve daire içleri düz mat; parlak radyal küre yok.
- Sesler grafiğe bağlı, ışıltısız, düşük; ding yok. Tarz 3'te ses efekti ve müzik yok.
- Tempo konuşmanın ritmindedir: geçiş için cümle arasına sessizlik eklenmez. Berk görünmüyorken cümle içi uzun duraklar kısaltılabilir.
- Toplantıda söylenen fiyat hiçbir shortta geçmez.

## Sıra

1. **Kesit.** Uzun videonun dökümünden tek fikri baştan sona taşıyan 30–60 saniyelik kesitler: güçlü ilk cümle, kendi içinde biten anlatım. Liste halinde önerir (başlık, süre, ilk cümle), seçimi kullanıcıya bırakırsın.
2. **Tarz tablosu (kilit 5).** Her short için tarz yazılır: «Shorts Tarzlari - Genel» belgesindeki tablo ve Mac'teki «shorts » klasörünün OKU dosyası. Tarzı sen önerir, kullanıcı onaylar; çeşitlilik için art arda aynı tarzı önermezsin. Tabloya yazılmadan kurgu başlamaz.
3. **Pilot.** İlk 10–20 saniye, sesli. Onay.
4. **Tam short.** Tarzın kalıp kodundan; yeni kod yazmadan önce tarzın klasöründeki koda bakarsın.
5. **Denetim.** Ölü alanlar, altyazı ile büyük yazının aynı sözcüğü iki kez göstermemesi, altyazı bandından geçen öğe varken altyazının gizlenmesi, ses düzeyi (−14 LUFS), asla listesi.
6. **Teslim ve kayıt.** Dosya adı tarz koduyla başlar (`T1_01_…`, `T3_11_…`), tarzın `ciktilar/` klasörüne girer. Uzun videonun kaydındaki `shorts` listesine no, başlık, tarz, durum ve dosya yazılır; tarz tablosu güncellenir.

## Yeni tarz

Kullanıcı yeni bir tarz isterse: referanslar tarzın `referans/` klasörüne, kare kare analiz, stil kitabı, `tarz_profili.json`, pilot, onay. Tarzı belli olmayan referans `_gelen` klasöründe bekler; oradaki hiçbir şey kurguda kullanılmaz. «Minimal Stil - Kare Analizi» bir aday referanstır, karar değildir.
