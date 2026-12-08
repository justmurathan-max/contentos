#!/usr/bin/env python3
"""3 Ara: Script görünümünün özeti veriden: çekilmeyen cümle yoksa "kapanış çekimde yok" yazmaz; özetin notu (ozet.not) gösterilir.
yama_arayuz5.py'den sonra, kur.py'den önce."""
import os
K = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = os.path.join(K, 'sablon.html')
s = open(P, encoding='utf-8').read()
def rep(a, b):
    global s
    assert s.count(a) == 1, a[:80]
    s = s.replace(a, b)
rep("""  let h = `<div class="sc-ozet"><b>Senaryo videoda %${o.yuzde} oranında var.</b> ${o.cumle} cümleden ${o.var} cümle aynı, ${o.farkli} cümle farklı söylenmiş; ${o.yok} cümle ve kapanış çekimde yok.<ol>`;""",
    """  const kapYok = yerler.some(y => /^Kapanış/.test(y.bol));
  let h = `<div class="sc-ozet"><b>Senaryo videoda %${o.yuzde} oranında var.</b> ${o.cumle} cümleden ${o.var} cümle aynı, ${o.farkli} cümle farklı söylenmiş`
    + (o.yok ? `; ${o.yok} cümle${kapYok ? ' ve kapanış' : ''} çekimde yok.` : '. Çekilmeyen cümle yok.') + (o.not ? ' ' + esc(o.not) : '') + '<ol>';""")
open(P, 'w', encoding='utf-8').write(s)
print('yama_script2 uygulandı')
