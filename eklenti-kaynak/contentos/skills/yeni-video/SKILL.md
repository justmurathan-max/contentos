---
name: yeni-video
description: "Yeni bir videonun kaydını açar ve hattı başlatır: panonun Yeni video formu, Ham durağı (ham dosyaların yeri, ayrı mikrofon, script, renk), Mac'te video klasörü. Kullanıcı \"yeni video\", \"şu videoyu kurgulayalım\", \"yeni çekim geldi\", \"bunu ContentOS'tan geçirelim\" dediğinde, panoda yeni video formu doldurulduğunda ya da ham çekim, mikrofon kaydı ya da script verdiğinde açılır."
---

# Yeni video

Bu oturumda açılmadıysa önce `contentos:ana-yonetici` becerisini açarsın.

Yeni video panodan açılır (Marka Beyni 14). Murathan Yeni video formunu doldurur ve `yeni/<id>` belgesi oluşur: `{ad, yer, mikrofon: var|yok|bilinmiyor, script: {tur: yapistir|dosya|klasorde|yok|bilinmiyor, metin, dosya}, renk: yapildi|yapilmadi|bilinmiyor, renkNot, hedef, not, zaman}`; `<id>` addan türer (küçük harf, tireli). Kullanıcı dosyaları sohbette verdiyse aynı alanları ondan çıkarırsın.

1. **Önce bak.** Panoda ve ContentOS klasöründe bu videonun kaydı var mı. Varsa yeni kayıt açmaz, `sonraki_adim`dan devam edersin.
2. **Kaynakları bul.** `yer` doluysa dosyalar yerinde okunur, kopyalanmaz; boşsa videonun `kaynak/` klasörüne beklenir. Ham video, ayrı mikrofon kaydı, script. Kare hızını, çözünürlüğü ve süreyi dosyadan ölçersin, sormazsın. Kurguya renk ayarı yapılmış kaynak girer (Marka Beyni 2): renk yapılmadıysa ya da bilinmiyorsa bunu eksik olarak yazarsın.
3. **Kaydı aç.** `contentos:video-kaydi` düzeniyle Mac'te `videolar/<id>/` (`durum.json`, `gunluk.md`, `kaynak/`), `asama: 0`. Mikrofon, script ve renk bilgisi kayda yazılır; günlüğe açılış satırı. Ham dosyaların klasörü belliyse ham kesim motorunun ayarını da kurarsın: `python3 motor/ham-kesim/hamkes.py kur <id> "<ham klasörün Mac yolu>"` (kameralar dosya adından; ayrı mikrofon `--ses`); video böylece akışa girer.
4. **Panoya yaz.** `videolar/<id>`: `{ad, sira, akis: 'ham', sende: [], varsayilan: 'ham', duraklar: {ham: {tip: 'ham', surum: 'Kontrol', surumId: 'k1', dosyalar: [{tur, ad, bilgi}], mesaj}}}`. Eksik varsa `sende: ['ham']` ve `mesaj`ta ne eksik olduğu.
5. **Marka Beyni'ni oku.** Bu oturumda okumadıysan baştan sona bir kez.
6. **Sıradaki iş.** Tamamsa sıradaki durak Kesim'dir (`contentos:ham-kesim`), `akis: 'kesim'`. Kesilmiş video geldiyse Harita (`contentos:kurgu-haritasi`). Ham durağı bir iştir: devir notunu yazar, ham kesimi yeni sohbette önerirsin (çekirdek, "Bir sohbet, bir iş"); kullanıcı aynı sohbette sürdürmek isterse sürdürürsün.

Video dış editöre gidecekse (yalnız ham kesim ve brief isteniyorsa) kayda `acik_notlar: ["dış editöre gidiyor"]` yazarsın; hat ham kesim ve `video-kurgu-briefi` becerisiyle biter.
