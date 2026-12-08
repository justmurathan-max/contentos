"""Sahne sayfasını kare kare çizer: python3 kare_ciz.py <sayfa.html> <önek> <t0> <kare_sayısı> [ilk_kare]
Her kare için window.kare(n, t) çağrılır (t = t0 + n/25), ekran görüntüsü cikti_kare/<önek>_NNNN.jpg olur."""
import asyncio, functools, http.server, sys, threading, time
from pathlib import Path
from playwright.async_api import async_playwright

KOK = Path(__file__).resolve().parent
SAYFA, ONEK, T0, ADET = sys.argv[1], sys.argv[2], float(sys.argv[3]), int(sys.argv[4])
ILK = int(sys.argv[5]) if len(sys.argv) > 5 else 0
CIK = KOK / "cikti_kare"
CIK.mkdir(exist_ok=True)


class Sessiz(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a):
        pass


async def main():
    s = http.server.ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(Sessiz, directory=str(KOK)))
    threading.Thread(target=s.serve_forever, daemon=True).start()
    async with async_playwright() as p:
        b = await p.chromium.launch()
        sf = await b.new_page(viewport={"width": 1920, "height": 1080}, device_scale_factor=1)
        hatalar = []
        sf.on("pageerror", lambda e: hatalar.append(str(e)))
        sf.on("console", lambda m: hatalar.append(m.text) if m.type == "error" else None)
        await sf.goto(f"http://127.0.0.1:{s.server_address[1]}/{SAYFA}")
        await sf.wait_for_function("window.hazir === true", timeout=30000)
        bas = time.time()
        for n in range(ILK, ILK + ADET):
            await sf.evaluate(f"window.kare({n}, {T0 + n / 25:.4f})")
            await sf.screenshot(path=str(CIK / f"{ONEK}_{n:04d}.jpg"), type="jpeg", quality=94)
            if hatalar:
                print("HATA", n, hatalar[:3]); break
        print(ONEK, "kare", ADET, f"{time.time() - bas:.1f} sn")
        await b.close()
    s.shutdown()


asyncio.run(main())
