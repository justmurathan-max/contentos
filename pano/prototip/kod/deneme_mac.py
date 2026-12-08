"""Claude bölümü denemesi (28 Kas): tarayıcıda kurulum metni; sahte masaüstü arayüzüyle Mac denemesinin dört adımı, komutların tırnakları, hata halleri."""
import asyncio, json
from playwright.async_api import async_playwright
U = 'http://localhost:8765/index.html#claude'

SAHTE = r"""
(() => {
  const komutlar = []; window.__komutlar = komutlar;
  const mod = window.__mod || 'iyi';
  const masa = {
    install: { state: async () => 'installed', request: async () => 'installed' },
    permissions: { request: async () => ({ 'full-access': mod === 'izinsiz' ? 'denied' : 'granted' }), manage: async () => {} },
    os: { info: async () => ({ hostname: 'mac-home', cpus: 10, username: 'murathan', homedir: '/Users/murathan' }) },
    fs: {
      exists: async p => p === '~/Claude Video Edit/ContentOS/videolar' || (mod !== 'claudesuz' && p === '~/.local/bin/claude'),
      readFile: async p => JSON.stringify({ sonraki_adim: "4K tam çizim sürüyor (2026-11-27, editör için: yalnız konuşma)" }),
    },
    childProcess: { exec: async (c, o) => {
      komutlar.push({ c, o });
      if (c.includes('whence')) return { stdout: '', stderr: '', code: 1 };
      if (c.includes('--version')) return { stdout: '2.1.4 (Claude Code)\n', stderr: '', code: 0 };
      if (mod === 'bozuk') return { stdout: 'zsh: bir uyarı\nnot json', stderr: '', code: 1 };
      return { stdout: 'zsh: bir uyarı\n{"type":"result","subtype":"success","is_error":false,"result":"Evet, hazırım.","session_id":"oturum-1"}', stderr: '', code: 0 };
    } },
    app: { dock: { setIcon: async u => { window.__ikon = u.length; return { written: true }; } } },
  };
  window.claude = { use: async n => n === 'desktop' ? masa : null };
})();
"""

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome')
        # 1) tarayıcı: masaüstü yok
        pg = await b.new_page(viewport={'width': 1440, 'height': 900}); hata = []
        pg.on('pageerror', lambda e: hata.append(str(e)))
        await pg.goto(U); await pg.wait_for_timeout(1500)
        print('1 tarayıcı | nav:', await pg.eval_on_selector_all('.sek button', 'b => b.map(x => x.textContent)'))
        print('   görünür:', await pg.evaluate("!document.getElementById('ek-claude').classList.contains('gizli')"), '|', (await pg.inner_text('#clSayfa')).replace('\n', ' / ')[:260])
        await pg.close()
        # 2) uygulama, her şey yolunda
        for mod in ['iyi', 'claudesuz', 'izinsiz', 'bozuk']:
            pg = await b.new_page(viewport={'width': 1440, 'height': 900})
            pg.on('pageerror', lambda e: hata.append(str(e)))
            await pg.add_init_script(f"window.__mod = {json.dumps(mod)};" + SAHTE)
            await pg.goto(U); await pg.wait_for_timeout(1500)
            await pg.click('#clDene'); await pg.wait_for_timeout(800)
            adim = await pg.eval_on_selector_all('#clSayfa .cl-adim li', 'l => l.map(x => x.className + " | " + x.querySelector("b").textContent + " | " + x.querySelector("span").textContent)')
            print(f'2 mod={mod} | düğme:', await pg.inner_text('#clDene'), '| izin düğmesi:', await pg.query_selector('#clIzin') is not None, '| ikon:', await pg.evaluate('window.__ikon || 0'))
            for a in adim: print('    ', a[:200])
            if mod == 'iyi':
                for k in await pg.evaluate('window.__komutlar'): print('    $', k['c'][:230])
                await pg.screenshot(path='/tmp/claude_bolum.png', full_page=False)
            await pg.close()
        # 3) telefon genişliği
        pg = await b.new_page(viewport={'width': 390, 'height': 800}); pg.on('pageerror', lambda e: hata.append(str(e)))
        await pg.goto(U); await pg.wait_for_timeout(1200)
        print('3 telefon taşma:', await pg.evaluate('document.documentElement.scrollWidth > window.innerWidth + 1'))
        print('hatalar:', hata or 'yok')
        await b.close()
asyncio.run(main())
