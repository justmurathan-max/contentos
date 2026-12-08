#!/usr/bin/env python3
"""Panonun Kareler ekranından gelen değişikliği sahnenin ayarına uygular (22 Kasım 2026).
sahne/<video>__<sahne> belgesinin degisiklik alanı: {olay: {ad: sn}, sure: sn, metin: {"ESKİ": "YENİ"}, satirlar: [...]}.
Değişiklik her zaman sahnenin kendi ayar dosyasına (taban) göre bütündür; yeniden uygulamak aynı sonucu verir.
Kullanım: python3 sahne_uygula.py <taban spec.json> '<degisiklik json>' <çıkış spec.json>
Sonra: node ../sahne/ke/ciz_anim.js <c1a|c2a|c3a|s5a>.html <çıkış spec.json> <sahne.mp4> <zemin_siyah.mkv>  (sahne/ke klasöründe)"""
import sys, json
taban = json.load(open(sys.argv[1], encoding='utf-8'))
d = json.loads(sys.argv[2])
s = json.loads(json.dumps(taban))
if d.get('olay'):
    s.setdefault('olay', {}).update({k: float(v) for k, v in d['olay'].items()})
if d.get('sure'):
    s['sure'] = float(d['sure'])
s['metin'] = {k: v for k, v in (d.get('metin') or {}).items() if isinstance(v, str) and v.strip() and v != k}
if d.get('satirlar'):
    s['satirlar'] = d['satirlar']
json.dump(s, open(sys.argv[3], 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('olay', list((d.get('olay') or {}).keys()), 'sure', s.get('sure'), 'metin', len(s['metin']), '->', sys.argv[3])
