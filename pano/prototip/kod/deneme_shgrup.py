"""Shorts listelerinde uzun videonun shortlarının açılıp kapanması denemesi (23 Kas). Prototip klasöründe:
python3 kod/aralik_sunucu.py . 8765, sonra python3 kod/deneme_shgrup.py. Ekran görüntüleri /tmp/ekran/sg*.png."""
import asyncio
from playwright.async_api import async_playwright

GRUP = '''(sel => { const b = document.querySelector(sel + ' [data-shkatla="ajan"]'); if (!b) return null; const a = b.closest('.vgrup').querySelector('.valt');
  return {acik: b.getAttribute('aria-expanded'), gorunen_short: [...a.querySelectorAll('.shalt')].filter(e => e.offsetParent).length, etiket: b.getAttribute('aria-label')}; })'''

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome')
        ctx = await b.new_context(viewport={'width': 1440, 'height': 900})
        pg = await ctx.new_page(); hata = []
        pg.on('pageerror', lambda e: hata.append(str(e)))
        await pg.goto('http://localhost:8765/index.html#shorts'); await pg.wait_for_timeout(1300)
        print('1 açılış', await pg.evaluate(GRUP, '#shListe'), '| KE oku', await pg.evaluate("!!document.querySelector('#shListe [data-shkatla=\"kendini-egit\"]')"))
        await pg.screenshot(path='/tmp/ekran/sg1_kapali.png', clip={'x': 0, 'y': 50, 'width': 230, 'height': 400})
        await pg.click('#shListe [data-shkatla="ajan"]'); await pg.wait_for_timeout(200)
        print('2 açınca', await pg.evaluate(GRUP, '#shListe'), '| seçili video', (await pg.evaluate('window.__pano.sh()'))['vid'])
        await pg.screenshot(path='/tmp/ekran/sg2_acik.png', clip={'x': 0, 'y': 50, 'width': 230, 'height': 650})
        await pg.reload(); await pg.wait_for_timeout(1300)
        print('3 yenileyince', await pg.evaluate(GRUP, '#shListe'))
        await pg.click('#shListe [data-shkatla="ajan"]'); await pg.wait_for_timeout(200)
        await pg.reload(); await pg.wait_for_timeout(1300)
        print('4 kapatıp yenileyince', await pg.evaluate(GRUP, '#shListe'))
        # başka yerden short açılınca ağaçta grubu açık
        await pg.evaluate("window.__pano.git('short-11')"); await pg.wait_for_timeout(900)
        # 23 Kas: İnceleme'nin solunda ağaç yerine shortun kartı ve aşamaları (aşama sayfası)
        print('5 short açık, sol', (await pg.inner_text('#liste')).replace('\n', ' | ')[:160], '| hash', await pg.evaluate('location.hash'), '| hub grubu', await pg.evaluate(GRUP, '#shListe'))
        await pg.screenshot(path='/tmp/ekran/sg3_agac.png', clip={'x': 0, 'y': 50, 'width': 260, 'height': 500})
        # satıra tıklamak hâlâ videoyu seçer
        await pg.click('.sek [data-ekran="shorts"]'); await pg.wait_for_timeout(600)
        await pg.click('#shListe [data-shvid="ajan"]'); await pg.wait_for_timeout(600)
        print('7 satır seçer', (await pg.evaluate('window.__pano.sh()'))['vid'], '| grup', await pg.evaluate(GRUP, '#shListe'))
        print('hatalar', hata)
        # dar ekran: yatay liste
        q = await ctx.new_page(); qh = []; q.on('pageerror', lambda e: qh.append(str(e)))
        await q.set_viewport_size({'width': 900, 'height': 800}); await q.goto('http://localhost:8765/index.html#shorts'); await q.wait_for_timeout(1200)
        await q.click('#shListe [data-shkatla="ajan"]'); await q.wait_for_timeout(200)
        print('8 dar ekran', await q.evaluate(GRUP, '#shListe'), 'hatalar', qh)
        await q.screenshot(path='/tmp/ekran/sg4_dar.png', clip={'x': 0, 'y': 50, 'width': 900, 'height': 120})
        await b.close()

asyncio.run(main())
