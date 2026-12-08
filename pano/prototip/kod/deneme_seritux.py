"""Shorts şeridi kullanım iyileştirmesi denemesi (23 Kas). Prototip klasöründe: python3 kod/aralik_sunucu.py . 8765, sonra python3 kod/deneme_seritux.py
Ekran görüntüleri /tmp/ekran/sx*.png."""
import asyncio
from playwright.async_api import async_playwright

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome')
        pg = await b.new_page(viewport={'width': 1440, 'height': 900})
        hata = []
        pg.on('pageerror', lambda e: hata.append(str(e)))
        pg.on('console', lambda m: hata.append('konsol: ' + m.text) if m.type == 'error' and 'favicon' not in m.text and 'Failed to load resource' not in m.text else None)
        await pg.goto('http://localhost:8765/index.html#shorts'); await pg.wait_for_timeout(1500)
        n = await pg.evaluate('''(() => ({bant: document.querySelectorAll('#shUzun .sh-bnd').length, blok: document.querySelectorAll('#shUzun .sh-blok').length,
            yuk: document.querySelector('#shUzun').offsetHeight, adlar: [...document.querySelectorAll('#shUzun .sh-bnd .ad')].map(e => e.textContent + (e.scrollWidth > e.clientWidth ? '(kesik)' : '')),
            lej: document.querySelector('#shSerit .sh-lej').innerText.replace(/\\n/g, ' | '), sekme: [...document.querySelectorAll('#shUzun .sh-blok')].filter(e => e.tabIndex === 0).length}))()''')
        print('1 şerit', n)
        # aday kartı
        b5 = await pg.query_selector('#shUzun [data-shsec="05"]'); bb = await b5.bounding_box()
        await pg.mouse.move(bb['x'] + bb['width'] / 2, bb['y'] + bb['height'] / 2); await pg.wait_for_timeout(250)
        print('2 kart', (await pg.inner_text('#shIpucu')).replace('\n', ' | '), '| görünür', await pg.is_visible('#shIpucu'))
        await pg.screenshot(path='/tmp/ekran/sx1_kart.png', clip={'x': 230, 'y': 0, 'width': 1210, 'height': 330})
        # boş yerde imleç
        c = await (await pg.query_selector('#shUzun')).bounding_box()
        xb = c['x'] + c['width'] * (720 / 1703.36)
        await pg.mouse.move(xb, c['y'] + 6); await pg.wait_for_timeout(200)
        print('3 imleç', await pg.is_visible('#shImlec'), '| söylenen kartı', (await pg.inner_text('#shIpucu')).replace('\n', ' | ') if await pg.is_visible('#shIpucu') else 'yok', '| ışıklı bant', await pg.eval_on_selector_all('#shUzun .sh-bnd.ust .ad', 'l => l.map(e => e.textContent)'))
        print('  dalga', await pg.evaluate("!!document.querySelector('#shUzun .sh-dalga path')"), '| seçili bant', await pg.evaluate("(document.querySelector('#shSecBant')||{style:{}}).style.width"))
        await pg.screenshot(path='/tmp/ekran/sx2_imlec.png', clip={'x': 230, 'y': 60, 'width': 1210, 'height': 200})
        # boş yere tıkla: pencere
        await pg.mouse.click(xb, c['y'] + 6); await pg.wait_for_timeout(250)
        print('4 pencere', (await pg.inner_text('#shPop')).replace('\n', ' | '), '| pin', await pg.is_visible('#shPin'))
        await pg.screenshot(path='/tmp/ekran/sx3_pencere.png', clip={'x': 230, 'y': 60, 'width': 1210, 'height': 240})
        # Esc kapatır, yeniden aç, düğmeye bas: Yeni kesit o anda
        await pg.keyboard.press('Escape'); await pg.wait_for_timeout(100)
        print('5 Esc sonrası pencere gizli', not await pg.is_visible('#shPop'))
        await pg.mouse.click(xb, c['y'] + 6); await pg.wait_for_timeout(200)
        t = float(await pg.get_attribute('#shPop [data-shyeni]', 'data-shyeni'))
        await pg.click('#shPop [data-shyeni]'); await pg.wait_for_timeout(900)
        d = await pg.evaluate('window.__pano.durum ? window.__pano.durum() : null')
        isik = await pg.evaluate('''(() => { const e = document.querySelector('#kstMetin .kw.isik'); if (!e) return null; const r = e.getBoundingClientRect(), m = document.querySelector('#kstMetin').getBoundingClientRect(); return {kelime: e.textContent, gorunur: r.top >= m.top - 2 && r.bottom <= m.bottom + 2}; })()''')
        kv = await pg.evaluate("(() => { const k = window.__pano.kst(); return k ? {t: Math.round(k.t * 10) / 10, yeni: k.yeni} : null; })()")
        print('6 Yeni kesit', 'hash', await pg.evaluate('location.hash'), '| t', t, '| oynatıcı', kv, '| ışıklı kelime', isik, '| durum', d)
        await pg.screenshot(path='/tmp/ekran/sx4_yenikesit.png')
        # Shorts'a dön: oklar
        await pg.click('.sek [data-ekran="shorts"]'); await pg.wait_for_timeout(900)
        await pg.focus('#shUzun .sh-blok.d-secili'); s0 = await pg.evaluate('window.__pano.sh().sec')
        await pg.keyboard.press('ArrowRight'); await pg.wait_for_timeout(300)
        s1 = await pg.evaluate('window.__pano.sh().sec'); od = await pg.evaluate("document.activeElement && document.activeElement.dataset.shsec")
        print('7 ok', s0, '->', s1, '| odak', od, '| kart', (await pg.inner_text('#shIpucu')).split('\n')[0] if await pg.is_visible('#shIpucu') else 'yok')
        await pg.keyboard.press('End'); await pg.wait_for_timeout(300); s2 = await pg.evaluate('window.__pano.sh().sec')
        await pg.keyboard.press('Home'); await pg.wait_for_timeout(300); s3 = await pg.evaluate('window.__pano.sh().sec')
        print('8 End', s2, '| Home', s3)
        await pg.screenshot(path='/tmp/ekran/sx5_ok.png', clip={'x': 230, 'y': 0, 'width': 1210, 'height': 330})
        # karar sonrası şerit: Sonra bak ve Ele
        await pg.click('#shUzun [data-shsec="02"]'); await pg.wait_for_timeout(300)
        await pg.click('[data-shk="sonra"]'); await pg.wait_for_timeout(300)
        await pg.click('[data-shk="ele"]'); await pg.wait_for_timeout(300)
        print('9 açıklama', (await pg.inner_text('#shSerit .sh-lej')).replace('\n', ' | '), '| seçili', await pg.evaluate('window.__pano.sh().sec'))
        await pg.screenshot(path='/tmp/ekran/sx6_karar.png', clip={'x': 230, 'y': 0, 'width': 1210, 'height': 330})
        print('hatalar', hata)
        # telefon
        tp = await b.new_page(viewport={'width': 390, 'height': 844}, device_scale_factor=2, has_touch=True, is_mobile=True)
        th = []; tp.on('pageerror', lambda e: th.append(str(e)))
        await tp.goto('http://localhost:8765/index.html#shorts'); await tp.wait_for_timeout(1500)
        k = await tp.evaluate('''(() => { const k = document.querySelector('#shKay'), s = document.querySelector('#shUzun .sh-blok.d-secili'), kr = k.getBoundingClientRect(), sr = s.getBoundingClientRect();
            const bl = [...document.querySelectorAll('#shUzun .sh-blok')].map(e => e.getBoundingClientRect()); let ust = 0; for (let i = 1; i < bl.length; i++) if (bl[i].top === bl[i-1].top && bl[i].left < bl[i-1].right - 1) ust++;
            return {kayar: k.scrollWidth > k.clientWidth, genislik: k.scrollWidth, secili_gorunur: sr.left >= kr.left - 1 && sr.right <= kr.right + 1, ust_uste: ust, ad_gorunur: getComputedStyle(document.querySelector('#shUzun .sh-bnd .ad')).display !== 'none'}; })()''')
        print('10 telefon', k)
        await tp.click('#shBas [data-shliste]'); await tp.wait_for_timeout(200); await tp.click('#shAday [data-shsec="12"]'); await tp.wait_for_timeout(500)
        k2 = await tp.evaluate('''(() => { const k = document.querySelector('#shKay'), s = document.querySelector('#shUzun .sh-blok.d-secili'), kr = k.getBoundingClientRect(), sr = s.getBoundingClientRect(); return {sec: s.dataset.shsec, kaydirma: Math.round(k.scrollLeft), gorunur: sr.left >= kr.left - 1 && sr.right <= kr.right + 1}; })()''')
        print('11 telefonda 12 seçilince', k2)
        el = await tp.query_selector('#shSerit'); bb = await el.bounding_box()
        await tp.screenshot(path='/tmp/ekran/sx7_tel.png', clip={'x': 0, 'y': max(0, bb['y'] - 20), 'width': 390, 'height': bb['height'] + 40})
        print('telefon hatalar', th)
        await b.close()

asyncio.run(main())
