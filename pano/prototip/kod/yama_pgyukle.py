#!/usr/bin/env python3
"""23 Kas yaması: Playground'da bilgisayardan yükleme hemen görünür.
Murathan (23 Kas, Yeni deneme formunun ekran görüntüsüyle): "bide hala burada bilgisayardan yükleme kısmı yok". Yükleme düğmesi
yalnız "Örnek video" seçilince açılıyordu (form türsüz açılıyordu). Artık form "Örnek video" seçili açılır; düğme
"Bilgisayardan video yükle", alan sürükle bırak da alır. "Sıfırdan animasyon" seçilince alan gizlenir (eskisi gibi).
Sıra: yama_shorts.py'den sonra."""
import os
K = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = os.path.join(K, 'sablon.html')
s = open(P, encoding='utf-8').read()


def rep(old, new):
    global s
    n = s.count(old)
    assert n == 1, (n, old[:90])
    s = s.replace(old, new)


rep(".fdosya{display:flex;align-items:center;gap:10px;font-size:13px;color:var(--ink2)}",
    ".fdosya{display:flex;align-items:center;gap:10px;font-size:13px;color:var(--ink2)}\n"
    ".pgbirak{flex-wrap:wrap;padding:16px;border:1px dashed var(--c4);border-radius:8px;transition:border-color .15s,background .15s}\n"
    ".pgbirak.uzerinde{border-color:var(--kir);background:var(--kirK)}")
rep("  if (e.target.closest('[data-pgyeni]')) { pgForm = { tur: null }; pgCiz();",
    "  if (e.target.closest('[data-pgyeni]')) { pgForm = { tur: 'video' }; pgCiz();")
rep("const ad = d ? esc(d.ad) + (d.kopya ? ` <small>kopya ${pgSn(d.kopya.bas)}–${pgSn(d.kopya.son)}, ${d.kopya.en}×${d.kopya.boy}</small>` : '') : k ? esc(k.ad) : 'Seçilmedi';",
    "const ad = d ? esc(d.ad) + (d.kopya ? ` <small>kopya ${pgSn(d.kopya.bas)}–${pgSn(d.kopya.son)}, ${d.kopya.en}×${d.kopya.boy}</small>` : '') : k ? esc(k.ad) : 'ya da videoyu buraya sürükle';")
rep("el.innerHTML = `<div class=\"fdosya\" style=\"margin-top:10px\"><button type=\"button\" class=\"d2 kucuk\" data-pgdosya=\"1\" ${calis ? 'disabled' : ''}>${DROP}Bilgisayardan seç</button>",
    "el.innerHTML = `<div class=\"fdosya pgbirak\" style=\"margin-top:10px\"><button type=\"button\" class=\"d2 kucuk\" data-pgdosya=\"1\" ${calis ? 'disabled' : ''}>${DROP}Bilgisayardan video yükle</button>")
rep("$('#pgDosya').addEventListener('change', e => pgDosyaAl(e.target.files[0]));",
    "$('#pgDosya').addEventListener('change', e => pgDosyaAl(e.target.files[0]));\n"
    "// sürükle bırak (23 Kas)\n"
    "const pgBirak = e => e.target && e.target.closest ? e.target.closest('#pgTurAlan .pgbirak') : null;\n"
    "pgE.addEventListener('dragover', e => { const z = pgBirak(e); if (!z || !e.dataTransfer || !Array.from(e.dataTransfer.types || []).includes('Files')) return; e.preventDefault(); e.dataTransfer.dropEffect = 'copy'; z.classList.add('uzerinde'); });\n"
    "pgE.addEventListener('dragleave', e => { const z = pgBirak(e); if (z && !z.contains(e.relatedTarget)) z.classList.remove('uzerinde'); });\n"
    "pgE.addEventListener('drop', e => { const z = pgBirak(e); if (!z) return; e.preventDefault(); z.classList.remove('uzerinde'); const f = e.dataTransfer && e.dataTransfer.files && e.dataTransfer.files[0]; if (f && !/hazirlaniyor|yukleniyor/.test((pgKop && pgKop.durum) || '')) { pgFormOku(); pgDosyaAl(f); } });")
open(P, 'w', encoding='utf-8').write(s)
print('pg yükleme yaması uygulandı:', len(s), 'bayt')
