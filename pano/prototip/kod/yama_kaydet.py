"""Kareler'de Kaydet'in geri bildirimi (23 Kas; Murathan: "kaydete bir kere basınca neden bişey olmuyor").
Kayıt oluyordu, ama "Kaydedildi" yazısı sağ sütunun en üstündeydi; uzun sahnede sütun aşağı kaydırılınca görünmüyordu,
düğme yalnız sönüyordu. Şimdi: düğmenin adı durumu söyler (Kaydet, Kaydediliyor…, Kaydedildi), aynı durum yazısı
düğmelerin hemen üstünde de görünür.
Sıra: ... yama_akis.py, yama_pano.py, bu dosya, sonra kur.py.
"""
import os
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
s = open('sablon.html', encoding='utf-8').read()

def rep(a, b):
    global s
    assert s.count(a) == 1, (s.count(a), a[:90])
    s = s.replace(a, b)

rep('</style>\n</head>', '#sKare #kDurum2{margin:12px 0 -6px}\n</style>\n</head>')
rep("h += `<div class=\"kdug2\"><button class=\"d2 birincil\" id=\"kKaydet\">Kaydet</button><button class=\"d2\" id=\"kSifirla\">Claude'un haline dön</button></div>`;",
    "h += `<p class=\"kdurum\" id=\"kDurum2\" aria-hidden=\"true\"></p><div class=\"kdug2\"><button class=\"d2 birincil\" id=\"kKaydet\">Kaydet</button><button class=\"d2\" id=\"kSifirla\">Claude'un haline dön</button></div>`;")
rep("  if (kb) kb.disabled = !kirli;\n}",
    "  const el2 = $('#kDurum2'); if (el2) { el2.textContent = el.textContent; el2.classList.toggle('var', el.classList.contains('var')); }\n"
    "  if (kb) { kb.disabled = !kirli || !!ked.kaydediyor; kb.textContent = ked.kaydediyor ? 'Kaydediliyor…' : !kirli && d ? 'Kaydedildi' : 'Kaydet'; }\n}")
rep("  el.textContent = kirli ? 'Kaydedilmemiş değişiklik var.'", "  el.textContent = ked.kaydediyor ? 'Kaydediliyor…' : kirli ? 'Kaydedilmemiş değişiklik var.'")
rep("  ked.kayitli = kSimdiki();\n  await yaz('sahne', anahtar(cur.id, o.id), temiz({ video: cur.id, sahne: o.id, specDosya: o.specDosya, degisiklik: f, not, zaman: simdiISO() }));\n  kDurumYaz();",
    "  ked.kayitli = kSimdiki(); const k0 = ked; k0.kaydediyor = true; kDurumYaz();\n"
    "  try { await yaz('sahne', anahtar(cur.id, o.id), temiz({ video: cur.id, sahne: o.id, specDosya: o.specDosya, degisiklik: f, not, zaman: simdiISO() })); } finally { k0.kaydediyor = false; }\n"
    "  kDurumYaz();")

open('sablon.html', 'w', encoding='utf-8').write(s)
print('sablon.html', len(s.encode('utf-8')), 'bayt')
