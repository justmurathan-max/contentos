---
name: shorts
description: "Uzun videodan dikey short çıkarır: kesit seçimi, tarz tablosu, tarzın profili, pilot ve tam short, ölü alanlar, ses, dosya düzeni. Kullanıcı \"shorts çıkar\", \"bu kesitten short yap\", \"tarz 1 ile yap\", \"reels\", \"shorts listesi\", \"şu short'u bitir\" dediğinde ve panoda kesit ya da tarz seçildiğinde açılır."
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
- Halka içi koyu sıvı zemin (kütüphanedeki 9), yavaşça akar; halka ve hat çizgileri Ajan neonu, ince; parlak radyal küre yok (Marka Beyni 13).
- Sesler grafiğe bağlı, ışıltısız, düşük; ding yok. Tarz 3'te ses efekti ve müzik yok.
- Tempo konuşmanın ritmindedir: geçiş için cümle arasına sessizlik eklenmez. Berk görünmüyorken cümle içi uzun duraklar kısaltılabilir.
- Toplantıda söylenen fiyat hiçbir shortta geçmez.

## Sıra (duraklar: Kesit → Tarz → Pilot → Short)

Panoda her short `videolar/short-<no>` belgesidir: `{ana, no, ad, alt, dikey: true, sure, akis, sende, varsayilan, duraklar}`. `ana` çıktığı uzun videonun id'sidir; short o videonun Shorts bölümünde durur, ayrı listelenmez (Marka Beyni 13).

1. **Kesit.** Uzun videonun dökümünden tek fikri baştan sona taşıyan 30–60 saniyelik kesitler: güçlü ilk cümle, kendi içinde biten anlatım. Liste halinde önerir (başlık, süre, ilk cümle), seçimi Murathan'a bırakırsın. Panonun Kesit ekranı ana videonun 9:16 vekilini (`vekil916`: orta kırpım, 180 sn'lik parçalar) ve dökümünü (`dokum`) kullanır; yeni videoda ikisini panoya koyarsın (`veri_kur.py`). Murathan kesitin başını ve sonunu ayarlar (`kesit/<short>`: `bas`, `son`, ana videoda saniye) ya da bütün scriptten yeni kesit seçer (`kesit/<ana>__k<zaman>`, `yeni: true`). Değişen kesit 4K kaynaktan yeni sınırlarla yeniden kesilir; pilot ya da short çizilmişse yeni kesitle yeniden çizilir. Yeni kesitten yeni short açılır.
2. **Tarz (kilit 5).** Tarzı sen önerir, panoya yazarsın (`duraklar.tarz`: `oneri`, `neden`); çeşitlilik için art arda aynı tarzı önermezsin. Murathan Tarz ekranında üç tarzın örneğini izler, seçer (`tarz/<short>`) ve onaylar (`onaylar/<short>__tarz__<surumId>`, `secim`; seçmeden onayladıysa önerilen tarz). Sonra tarz tablosu: «Shorts Tarzlari - Genel» belgesindeki tablo, Mac'teki «Short Form» klasörünün OKU dosyası ve uzun videonun `durum.json`undaki `shorts`. Tabloya yazılmadan kurgu başlamaz. `akis: 'pilot'`.
3. **Pilot.** İlk 10–20 saniye, sesli. Panoda `duraklar.pilot` (`tip: 'oynatici'`, `onay: '<short>__pilot__<surum>'`), `sende: ['pilot']`. Onay.
4. **Short.** Tarzın kalıp kodundan; yeni kod yazmadan önce tarzın klasöründeki koda bakarsın. Panoda `duraklar.short`.
5. **Denetim.** Ölü alanlar, altyazı ile büyük yazının aynı sözcüğü iki kez göstermemesi, altyazı bandından geçen öğe varken altyazının gizlenmesi, ses düzeyi (−14 LUFS), asla listesi.
6. **Teslim ve kayıt.** Dosya adı tarz koduyla başlar (`T1_01_…`, `T3_11_…`), tarzın `ciktilar/` klasörüne girer. Uzun videonun kaydındaki `shorts` listesine no, başlık, tarz, durum ve dosya yazılır; tarz tablosu güncellenir. Yayın günü Takvim'den (`contentos:denetim-ve-teslim`).

Her durak bir iştir; durak bitince devir notu (çekirdek, "Bir sohbet, bir iş"). Birkaç shortun aynı durağı bir sohbette birlikte yapılabilir.

## Yeni tarz

Kullanıcı yeni bir tarz isterse: referanslar tarzın `referans/` klasörüne, kare kare analiz, stil kitabı, `tarz_profili.json`, pilot, onay. Tarzı belli olmayan referans `_gelen` klasöründe bekler; oradaki hiçbir şey kurguda kullanılmaz. «Minimal Stil - Kare Analizi» bir aday referanstır, karar değildir.
