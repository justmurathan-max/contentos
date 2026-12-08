"""Ses ekranı verisi veri.json'a (25 Kas; Murathan: "buradaki ses kısmında her detay için seçenekler olsun. SS ya da video için ekran da olsun").
Ajan'ın 22 ses türüne videodaki an (ekran: klip, kare, süre, videodaki zaman, an, olaylar, etiket) ve her adayın görüntüyle çalan sesi (ekranSes);
editör paketli 5 türe (dönüş tıkı, siyah ekran sesleri) Epidemic adayları. Girdi: kod/girdi/ajan_ses_ekran.json
(pano/aktar/ses_ekran/: plan.json, kes.sh; bulutta hazırlayan betikler aynı klasörde). Tekrar çalıştırılabilir; veri_kur.py ve veri_shorts.py'den sonra."""
import json, os
K = os.path.dirname(os.path.abspath(__file__))
V = os.path.join(K, '..', 'veri.json')
v = json.load(open(V, encoding='utf-8'))
E = json.load(open(os.path.join(K, 'girdi', 'ajan_ses_ekran.json'), encoding='utf-8'))['turler']
aj = next(x for x in v['videolar'] if x['id'] == 'ajan')
import re
def ETIKET(e):
    """olay listesindeki teknik adlar ekranda okunur olsun"""
    if re.match(r'^sr\d+', e): return 'ekran kaydı girişi'
    if re.match(r'^anim\w*\s*→\s*Berk', e): return "animasyondan Berk'e"
    if e.startswith('uğultu'): return 'animasyonun altında'
    return e
n = 0
for t in aj['ses']['turler']:
    e = E.get(t['k'])
    if not e: continue
    t['ekran'] = {k: e[k] for k in ('klip', 'kare', 'kareT', 'sure', 't', 'an', 'olay', 'etiket') if k in e}
    t['ekran']['etiket'] = ETIKET(t['ekran'].get('etiket', ''))
    var = {o.get('eid') for o in t['aday'] if o.get('eid')}
    for o in e['yeniAday']:
        if o['eid'] not in var: t['aday'].append(o); n += 1
    for i, o in enumerate(t['aday']):
        p = e['ses'].get(f'a{i}')
        if p: o['ekranSes'] = p
        else: o.pop('ekranSes', None)
json.dump(v, open(V, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
print('ses ekranı:', sum(1 for t in aj['ses']['turler'] if t.get('ekran')), 'tür,', n, 'yeni aday')
