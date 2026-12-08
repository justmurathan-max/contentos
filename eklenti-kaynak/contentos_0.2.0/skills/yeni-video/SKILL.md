---
name: yeni-video
description: "Yeni bir videonun kaydını açar ve hattı başlatır. Kullanıcı \"yeni video\", \"şu videoyu kurgulayalım\", \"yeni çekim geldi\", \"bunu ContentOS'tan geçirelim\" dediğinde ya da ham çekim, mikrofon kaydı ya da script verdiğinde açılır."
---

# Yeni video

Bu oturumda açılmadıysa önce `contentos:ana-yonetici` becerisini açarsın.

1. **Önce bak.** ContentOS klasöründe bu videonun kaydı var mı. Varsa yeni kayıt açmaz, `sonraki_adim`dan devam edersin.
2. **Kaynakları bul.** Kullanıcının verdiği dosyalara ve Mac'teki klasöre bakarsın: ham video, ayrı mikrofon kaydı, script. Kare hızını ve çözünürlüğü dosyadan ölçersin, sormazsın. Bulamadığın tek şeyi sorarsın (çoğu zaman: script nerede, ayrı ses kaydı var mı).
3. **Kaydı aç.** `contentos:video-kaydi` düzeniyle klasörü ve `durum.json`u kurarsın: ad, başlık, kaynak yolları, `asama: 0`. Günlüğe açılış satırı.
4. **Marka Beyni'ni oku.** Bu oturumda okumadıysan baştan sona bir kez.
5. **Nereden başlanacağını söyle ve başla.** Ham çekim geldiyse `contentos:ham-kesim`. Kesilmiş video geldiyse `contentos:kurgu-haritasi`. Tek cümleyle ne yaptığını söyler, işe geçersin; plan onayı beklemezsin.

Video dış editöre gidecekse (yalnız ham kesim ve brief isteniyorsa) kayda `acik_notlar: ["dış editöre gidiyor"]` yazarsın; hat ham kesim ve `video-kurgu-briefi` becerisiyle biter.
