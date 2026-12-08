#!/usr/bin/env python3
"""sablon.html + veri.json -> index.html (veri sayfaya gömülür)."""
import json, os, re
K = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
s = open(os.path.join(K, 'sablon.html'), encoding='utf-8').read()
veri = open(os.path.join(K, 'veri.json'), encoding='utf-8').read()
json.loads(veri)
veri = veri.replace('</', '<\\/')
assert s.count('__VERI__') == 1
out = s.replace('__VERI__', veri)
open(os.path.join(K, 'index.html'), 'w', encoding='utf-8').write(out)
js = re.search(r'<script>\n(.*)</script>', out, re.S).group(1)
open('/tmp/pano_js.js', 'w', encoding='utf-8').write(js)
print('index.html', len(out.encode('utf-8')), 'bayt')
