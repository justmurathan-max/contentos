#!/usr/bin/env python3
"""23 Kas yaması 10: kitle çizilen sahneler Kareler'de canlı (alt metin, siyah ekran).
Murathan, 22 Kas gece, Claude'un dört önerisine: "hepsi olsun". Öneri 1: "Kareler'deki 17 sahnenin 8'i (siyah ekran, alt metin,
yan metin, haber, dâhiler) şu an yalnız istek alıyor. Bunlar da neon sahneler gibi oynar, yazıyı ya da zamanı değiştirince sonucu
hemen görürsün."

- Kitin sayfası `sahne/kit/<tür>.html` (öğede `sayfa`); `kur(spec)` satırları ve olayları (alt metin: cümle başı ve sonu; siyah
  ekran: konuşmanın sonu) alır, kitin zamanlamasını sayfada yeniden hesaplar. Editör kit öğesinde satırları spec'e koyar ve satır
  yazılırken sahneyi yeniden kurar. Videoya çizim yine kitle (Claude "devam"da).
- Yan metin, haber kartı ve dâhiler bu turda istek olarak kalır (kitlerin paneli, sayfa yakalaması ve kart modeli henüz tarayıcıda yok).
"""
import os
K = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = os.path.join(K, 'sablon.html')
s = open(P, encoding='utf-8').read()


def rep(old, new, n=1):
    global s
    c = s.count(old)
    assert c == n, (c, old[:90])
    s = s.replace(old, new)


rep('<iframe id="kifr" src="sahne/ke/${esc(o.js)}.html"', '<iframe id="kifr" src="${esc(o.sayfa || \'sahne/ke/\' + o.js + \'.html\')}"')
rep("function kKur() { const w = kW(); if (!w) return; try { w.METIN = ked.spec.metin || {};",
    "function kKur() { const w = kW(); if (!w) return; try { if (ked.o.kit) ked.spec.satirlar = ked.satirlar.map(x => String(x).trim()).filter(Boolean); w.METIN = ked.spec.metin || {};")
rep("ked.satirlar[i] = t.value; t.classList.toggle('degisti', t.value !== (ked.o.satirlar[i] || '')); }",
    "ked.satirlar[i] = t.value; t.classList.toggle('degisti', t.value !== (ked.o.satirlar[i] || '')); if (ked.o.kit && !ked.klip) kKurSonra(); }")
rep("'Çizgileri sürükle: sahnedeki hareket o ana kayar.'",
    "(ked && ked.o.kit ? 'Satırı ya da çizgiyi değiştir; yazı o anda yeniden dizilir.' : 'Çizgileri sürükle: sahnedeki hareket o ana kayar.')", 2)

open(P, 'w', encoding='utf-8').write(s)
print('kit yaması uygulandı:', len(s), 'bayt')
