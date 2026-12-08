"""Instagram önizlemesi denemesi (30 Kas). Prototip klasöründe: python3 kod/aralik_sunucu.py . 8765, sonra python3 kod/deneme_insta.py
Yerel denemede veritabanı yok: takvim canlıdaki gibi sayfaya konur, yüklemeler sayfanın deneme kancasıyla (__igYukleTest) yerelde kalır.
Deneme görselleri /tmp/ig/girdi/ (kapak_01.png 1080x1920 yazı ortada, kapak_13.png yazı üstte, dort_bes.png 4:5, eski_1-3.png, avatar.png).
Ekran görüntüleri /tmp/ekran/ig*.png."""
import asyncio, json
from playwright.async_api import async_playwright

TAKVIM = [
    {'id': 'kendini-egit', 'gun': '2026-11-25', 'saat': '09:16', 'tur': 'long', 'video': 'kendini-egit'},
    {'id': 'short-01', 'gun': '2026-12-04', 'saat': '12:30', 'tur': 'short', 'video': 'ajan'},
    {'id': 'short-02', 'gun': '2026-11-26', 'saat': '', 'tur': 'short', 'video': 'ajan'},
    {'id': 'short-03', 'gun': '2026-12-01', 'saat': '', 'tur': 'short', 'video': 'ajan'},
    {'id': 'short-04', 'gun': '2026-11-26', 'saat': '', 'tur': 'short', 'video': 'ajan'},
    {'id': 'short-06', 'gun': '2026-12-10', 'saat': '', 'tur': 'short', 'video': 'ajan'},
    {'id': 'short-11', 'gun': '2026-12-05', 'saat': '', 'tur': 'short', 'video': 'ajan'},
    {'id': 'short-12', 'gun': '2026-11-28', 'saat': '', 'tur': 'short', 'video': 'ajan'},
    {'id': 'short-13', 'gun': '2026-12-02', 'saat': '', 'tur': 'short', 'video': 'ajan'},
]
G = '/tmp/ig/girdi/'


async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome')
        cx = await b.new_context(viewport={'width': 1440, 'height': 900}, timezone_id='Europe/Istanbul')
        pg = await cx.new_page()
        hata = []
        pg.on('pageerror', lambda e: hata.append(str(e)))
        pg.on('console', lambda m: hata.append('konsol: ' + m.text) if m.type == 'error' and 'favicon' not in m.text and 'Failed to load resource' not in m.text else None)
        await pg.goto('http://localhost:8765/index.html#shorts'); await pg.wait_for_timeout(1500)
        await pg.evaluate("() => { window.__igYukleTest = async f => ({ url: URL.createObjectURL(f), id: 'deneme-' + f.name }); }")
        await pg.evaluate("t => { window.__pano.veri.takvim = t; window.__pano.yenile('takvim'); }", TAKVIM)
        await pg.wait_for_timeout(400)
        ig = lambda: pg.evaluate('window.__pano.ig()')
        d = await ig(); print('açılış', d['gun'], d['hafta'], d['izgara'][:8])
        print('özet:', await pg.inner_text('.ig-ozet'))
        await pg.screenshot(path='/tmp/ekran/ig1_bugun.png')
        # Cuma
        await pg.click('.ig-g[data-iggun="2026-12-04"]'); await pg.wait_for_timeout(300)
        d = await ig(); print('cuma', d['gun'], d['izgara'][:8])
        assert d['izgara'][:6] == ['short-01', 'short-13', 'short-03', 'short-12', 'short-04', 'short-02'], d['izgara']
        print('kart:', (await pg.inner_text('.ig-kart')).replace('\n', ' | ')[:200])
        await pg.screenshot(path='/tmp/ekran/ig2_cuma.png')
        # kapak yükle (Cuma'nın shortu)
        async with pg.expect_file_chooser() as fc:
            await pg.click('[data-igyukle="short-01"]')
        await (await fc.value).set_files(G + 'kapak_01.png'); await pg.wait_for_timeout(800)
        k = await pg.evaluate("JSON.stringify(window.__pano.veri.kapak)"); print('kapak kaydı', k[:220])
        bg = await pg.evaluate("getComputedStyle(document.querySelector('#shIg .ig-t[data-igs=\"short-01\"]')).backgroundImage.slice(0,30)"); print('ızgara kapağı', bg)
        await pg.wait_for_timeout(1800)
        await pg.screenshot(path='/tmp/ekran/ig3_kapak.png')
        # Çarşamba: yazısı üstte kalan kapak -> profilde kesilir; çerçeveyi yukarı çek
        await pg.click('.ig-g[data-iggun="2026-12-02"]'); await pg.wait_for_timeout(300)
        async with pg.expect_file_chooser() as fc:
            await pg.click('[data-igyukle="short-13"]')
        await (await fc.value).set_files(G + 'kapak_13.png'); await pg.wait_for_timeout(800)
        await pg.screenshot(path='/tmp/ekran/ig4_carsamba_once.png')
        ed = await (await pg.query_selector('.ig-ed[data-iged="short-13"]')).bounding_box()
        x = ed['x'] + ed['width'] / 2
        await pg.mouse.move(x, ed['y'] + ed['height'] / 2); await pg.mouse.down(); await pg.mouse.move(x, ed['y'] + 2, steps=8); await pg.mouse.up(); await pg.wait_for_timeout(500)
        k13 = await pg.evaluate("(window.__pano.veri.kapak.find(k => k.id === 'short-13') || {})"); print('short-13 y', k13.get('y'), 'yZaman' in k13)
        assert k13.get('y') == 0, k13
        pos = await pg.evaluate("document.querySelector('#shIg .ig-t[data-igs=\"short-13\"]').style.backgroundPosition"); print('ızgara konumu', pos)
        await pg.screenshot(path='/tmp/ekran/ig5_carsamba_sonra.png')
        # klavye: çerçeve, Boşluk ortalar; panelde Shorts kısayolları çalışmaz
        kesit0 = await pg.evaluate("JSON.stringify(window.__pano.veri.kesit)")
        await pg.focus('.ig-ed[data-iged="short-13"]'); await pg.keyboard.press('ArrowDown'); await pg.keyboard.press('ArrowDown'); await pg.wait_for_timeout(700)
        print('klavye y', await pg.evaluate("(window.__pano.veri.kapak.find(k => k.id === 'short-13') || {}).y"))
        await pg.focus('.ig-g[data-iggun="2026-12-02"]'); await pg.keyboard.press('e'); await pg.keyboard.press('o'); await pg.keyboard.press('ArrowRight'); await pg.wait_for_timeout(300)
        d = await ig(); print('ok tuşu ->', d['gun'], '| kesit değişmedi:', kesit0 == await pg.evaluate("JSON.stringify(window.__pano.veri.kesit)"))
        # Reels sekmesi
        await pg.click('.ig-g[data-iggun="2026-12-04"]'); await pg.click('[data-igsekme="reels"]'); await pg.wait_for_timeout(300)
        await pg.screenshot(path='/tmp/ekran/ig6_reels.png')
        await pg.click('[data-igsekme="izgara"]'); await pg.wait_for_timeout(200)
        # 4:5 görsel uyarısı (Cumartesi)
        await pg.click('.ig-g[data-iggun="2026-12-05"]'); await pg.wait_for_timeout(200)
        async with pg.expect_file_chooser() as fc:
            await pg.click('[data-igyukle="short-11"]')
        await (await fc.value).set_files(G + 'dort_bes.png'); await pg.wait_for_timeout(800)
        print('uyarı:', await pg.inner_text('.ig-kart .kp.uy'))
        # kaldır ve geri al
        await pg.click('[data-igkaldir="short-11"]'); await pg.wait_for_timeout(300)
        print('kaldırıldı:', await pg.inner_text('.ig-mesaj'), '| kayıt var mı', await pg.evaluate("window.__pano.veri.kapak.some(k => k.id === 'short-11')"))
        await pg.click('[data-ig="geriAl"]'); await pg.wait_for_timeout(300)
        print('geri alındı:', await pg.evaluate("window.__pano.veri.kapak.some(k => k.id === 'short-11')"))
        # profil bilgileri
        await pg.click('[data-ig="duzenle"]'); await pg.wait_for_timeout(200)
        await pg.fill('[data-igf="kullanici"]', 'berksezgin'); await pg.fill('[data-igf="kategori"]', 'Girişimci')
        await pg.fill('[data-igf="bio"]', 'Yapay zekâ ile iş kuruyorum.\nFounderOS'); await pg.fill('[data-igf="gonderi"]', '214'); await pg.fill('[data-igf="takipci"]', '48,3 B'); await pg.fill('[data-igf="takip"]', '310')
        # yazarken arka planda veri değişirse taslak kaybolmasın
        await pg.evaluate("window.__pano.yenile('takvim')"); await pg.wait_for_timeout(200)
        print('taslak korundu:', await pg.input_value('[data-igf="takipci"]'))
        async with pg.expect_file_chooser() as fc:
            await pg.click('[data-ig="avatar"]')
        await (await fc.value).set_files(G + 'avatar.png'); await pg.wait_for_timeout(600)
        print('taslak avatardan sonra:', await pg.input_value('[data-igf="takip"]'))
        await pg.click('[data-ig="kaydet"]'); await pg.wait_for_timeout(300)
        print('başlık:', (await pg.inner_text('.ig-pro')).replace('\n', ' | ')[:160])
        # önceki gönderiler: üç görsel, birini sabitle
        async with pg.expect_file_chooser() as fc:
            await pg.click('[data-ig="oncekiEkle"]')
        await (await fc.value).set_files([G + 'eski_1.png', G + 'eski_2.png', G + 'eski_3.png']); await pg.wait_for_timeout(1200)
        await pg.hover('.ig-ol .o:nth-child(3)'); await pg.click('[data-igsabit="2"]'); await pg.wait_for_timeout(300)
        d = await ig(); print('önceki ve sabit:', d['izgara'][:12])
        assert d['izgara'][0] == 'eski' and d['izgara'][1] == 'short-11', d['izgara']
        await pg.evaluate("document.querySelector('#shIg').scrollTo(0, 0)")
        await pg.screenshot(path='/tmp/ekran/ig7_profil.png')
        await pg.evaluate("document.querySelector('#shIg').scrollTo(0, 99999)"); await pg.wait_for_timeout(200)
        await pg.screenshot(path='/tmp/ekran/ig8_alt.png')
        # boş gün: takvimde olmayan short o güne konur
        await pg.evaluate("() => { window.__pano.veri.takvim = window.__pano.veri.takvim.filter(t => t.id !== 'short-06'); window.__pano.yenile('takvim'); }")
        await pg.click('.ig-g[data-iggun="2026-12-03"]'); await pg.wait_for_timeout(200)
        print('boş gün:', (await pg.inner_text('.ig-kart')).replace('\n', ' | '))
        await pg.click('[data-igkoy="short-06"]'); await pg.wait_for_timeout(300)
        print('konuldu:', await pg.evaluate("JSON.stringify(window.__pano.veri.takvim.find(t => t.id === 'short-06'))"))
        # saat değişimi
        await pg.fill('[data-igsaat="short-06"]', '18:45'); await pg.dispatch_event('[data-igsaat="short-06"]', 'change'); await pg.wait_for_timeout(300)
        print('saat:', await pg.evaluate("(window.__pano.veri.takvim.find(t => t.id === 'short-06') || {}).saat"))
        # hafta oku: sonraki hafta aynı gün
        await pg.evaluate("() => { document.querySelector('#shIg').scrollTo(0, 0); window.scrollTo(0, 0); }")
        await pg.click('[data-ig="ileri"]'); await pg.wait_for_timeout(200)
        d = await ig(); print('sonraki hafta', d['hafta'], d['gun'])
        await pg.click('[data-ig="buhafta"]'); await pg.wait_for_timeout(200)
        d = await ig(); print('bu hafta', d['hafta'], d['gun'])
        # Claude'a gidecek: kapaklar
        await pg.evaluate("window.__pano.kontrol({son:'2026-11-29T00:00:00Z'})"); await pg.wait_for_timeout(200)
        await pg.click('#kutuBtn'); await pg.wait_for_timeout(300)
        print('kutu:', (await pg.inner_text('#kpop')).replace('\n', ' | ')[:300])
        await pg.click('#kpop [data-kutugit="ig:short-13"]'); await pg.wait_for_timeout(500)
        d = await ig(); print('kutudan:', d['gun'], await pg.evaluate('location.hash'))
        # kapat ve aç
        await pg.click('[data-ig="kapat"]'); await pg.wait_for_timeout(200)
        await pg.screenshot(path='/tmp/ekran/ig9_kapali.png')
        print('kapalı:', (await ig())['acik'], await pg.evaluate("localStorage.getItem('pano.igAcik')"))
        await pg.click('[data-ig="ac"]'); await pg.wait_for_timeout(200)
        # dar ekran
        await pg.set_viewport_size({'width': 1000, 'height': 900}); await pg.wait_for_timeout(300)
        await pg.screenshot(path='/tmp/ekran/ig10_dar.png', full_page=True)
        await pg.set_viewport_size({'width': 1280, 'height': 800}); await pg.wait_for_timeout(300)
        await pg.screenshot(path='/tmp/ekran/ig11_1280.png')
        print('hatalar:', hata)
        await b.close()

if __name__ == "__main__":
    asyncio.run(main())
