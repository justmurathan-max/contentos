#!/usr/bin/env python3
"""2 Ara yaması: Kesim ekranı ham kesimi de gösterir (videonun `kesim` alanında mod: 'ham').
Ham kesimde metin ham çekimin tamamıdır; kesimler Claude'un attığı yerler, tıklanınca geri gelir.
Veriden okunanlar (yoksa Kendini Eğit'in kısaltma önerisindeki eski metinler kalır):
bilgi, acik, eylem, etiket, istenecek, onayAcik, onayliAcik, sabit (listelenmeyen duraklama kısaltmaları, sn),
kesimlerde v (kesilmiş videodaki yeri, sn)."""
import os
K = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = os.path.join(K, 'sablon.html')
s = open(P, encoding='utf-8').read()
if 'K.sabit' in s:
    raise SystemExit('yama_hamkesim zaten uygulanmış')

def rep(old, new):
    global s
    n = s.count(old)
    assert n == 1, (n, old[:90])
    s = s.replace(old, new)

# bilgi satırı
rep("$('#kBilgi').textContent = `İlk 5 dakika (0:00–${kisa(K.ilk5)}) Önizleme'de; öneri ${kisa(K.ilk5)}'dan başlar. Bir kesime tıklayınca kalır ya da gider.`;",
    "$('#kBilgi').textContent = K.bilgi || `İlk 5 dakika (0:00–${kisa(K.ilk5)}) Önizleme'de; öneri ${kisa(K.ilk5)}'dan başlar. Bir kesime tıklayınca kalır ya da gider.`;")

# özet: listelenmeyen duraklama kısaltmaları da düşülür
rep("""  const kaz = K.kesimler.filter(k => s.has(k.no)).reduce((t, k) => t + k.b - k.a, 0);
  $('#kOzet').innerHTML = `<span class="once">${dk(K.sure)}</span>${OK}<b>${dk(K.sure - kaz)}</b>`;
  $('#kAlt').textContent = s.size ? `${s.size} kesim, ${dk(kaz)} kısalır` : 'Kesim seçilmedi';""",
    """  const kaz = K.kesimler.filter(k => s.has(k.no)).reduce((t, k) => t + k.b - k.a, 0), sb = K.sabit || 0;
  $('#kOzet').innerHTML = `<span class="once">${dk(K.sure)}</span>${OK}<b>${dk(K.sure - sb - kaz)}</b>`;
  $('#kAlt').textContent = (s.size ? `${s.size} kesim, ${dk(kaz)} kısalır` : 'Kesim seçilmedi') + (sb ? ` · duraklamalar ${dk(sb)}` : '');""")

# listede kesilmiş videodaki yeri
rep("""<span>${dk(k.a)}</span><span class="sn">${Math.round(k.b - k.a)} sn</span>""",
    """${k.v != null ? `<span>videoda ${dk(k.v)}</span><span class="sn">kaynak ${dk(k.a)}</span>` : `<span>${dk(k.a)}</span>`}<span class="sn">${Math.round(k.b - k.a)} sn</span>""")

# sağdaki iş kartı
rep("""    return { et: 'Kesimden sonra', bas: dk(K.sure - kaz), buyuk: true, alt: `${zamanDan(K.sure)} −${dk(kaz)} · ${sec_.size} kesim`, acik: onayli ? 'Onaylandı; Claude seçtiğin kesimleri uygulayacak, yeni sürüm panoya gelecek.' : 'Onaylayınca Claude seçtiğin kesimleri uygular; yeni sürüm panoya gelir.' };""",
    """    const sb = K.sabit || 0;
    return { et: 'Kesimden sonra', bas: dk(K.sure - sb - kaz), buyuk: true, alt: `${zamanDan(K.sure)} −${dk(kaz + sb)} · ${sec_.size} kesim`, acik: onayli ? (K.onayliAcik || 'Onaylandı; Claude seçtiğin kesimleri uygulayacak, yeni sürüm panoya gelecek.') : (K.onayAcik || 'Onaylayınca Claude seçtiğin kesimleri uygular; yeni sürüm panoya gelir.') };""")

# aşamanın tek cümlelik açıklaması
rep("""  if (t === 'kesim') return `Claude scripti okuyup ${x.kesim ? x.kesim.kesimler.length : ''} kesim önerdi. Her birini tek tıkla tut ya da at; toplam süre o anda değişir.`;""",
    """  if (t === 'kesim') return (x.kesim && x.kesim.acik) || `Claude scripti okuyup ${x.kesim ? x.kesim.kesimler.length : ''} kesim önerdi. Her birini tek tıkla tut ya da at; toplam süre o anda değişir.`;""")

# senden istenecekler
rep("""const istenecek = (x, d) => ISTENECEK[(x.dikey ? 's.' : '') + d] || ISTENECEK[d] || [bilgi(x, d).s || ''];""",
    """const istenecek = (x, d) => (d === 'kesim' && x.kesim && x.kesim.istenecek) || ISTENECEK[(x.dikey ? 's.' : '') + d] || ISTENECEK[d] || [bilgi(x, d).s || ''];""")

# eylem adları
rep("""  return ({ kesim: 'Kesimleri seç', ses: 'Sesleri seç', ham: 'Formu tamamla', tarz: 'Tarz seç', oynatici: 'İzle', kareler: 'Kareleri aç' })[g.tip] || 'Aç';""",
    """  return ({ kesim: (x.kesim && x.kesim.eylem) || 'Kesimleri seç', ses: 'Sesleri seç', ham: 'Formu tamamla', tarz: 'Tarz seç', oynatici: 'İzle', kareler: 'Kareleri aç' })[g.tip] || 'Aç';""")
rep("""  return ({ ham: 'Formu tamamla', kesim: 'Kesimleri seç', harita:""",
    """  return ({ ham: 'Formu tamamla', kesim: (x.kesim && x.kesim.eylem) || 'Kesimleri seç', harita:""")

# pipeline kartındaki kısa satır
rep("""  if (g.tip === 'kesim' && x.kesim) p.push(x.kesim.kesimler.length + ' kesim önerisi');""",
    """  if (g.tip === 'kesim' && x.kesim) p.push(x.kesim.kesimler.length + ' ' + (x.kesim.etiket || 'kesim önerisi'));""")

open(P, 'w', encoding='utf-8').write(s)
print('yama_hamkesim uygulandı')
