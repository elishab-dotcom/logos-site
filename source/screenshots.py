import asyncio, os
from playwright.async_api import async_playwright
OUT = "/home/claude/logos/screenshots"
PAGES = ["index","services","seo","content-marketing","meta-ads","who-we-serve","about","free-audit","contact","faq","thank-you","404","privacy","terms"]
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch()
        for w, label in ((1440,"desktop"),(390,"phone")):
            ctx = await b.new_context(viewport={'width': w, 'height': 900 if w>400 else 844}, device_scale_factor=1)
            pg = await ctx.new_page()
            for name in PAGES:
                await pg.goto(f"http://127.0.0.1:8765/{name}.html", wait_until="networkidle")
                await pg.add_style_tag(content="html{scroll-behavior:auto !important}")
                h = await pg.evaluate("document.body.scrollHeight")
                for y in range(0, h, 600):
                    await pg.evaluate(f"window.scrollTo(0,{y})"); await pg.wait_for_timeout(90)
                await pg.evaluate("window.scrollTo(0,0)")
                await pg.wait_for_timeout(3600 if name == "index" else 700)
                if label == "phone":
                    # viewport shot first (shows sticky bar), then hide the bar for the full-page capture
                    if name == "index":
                        await pg.screenshot(path=f"{OUT}/home-phone-viewport.png")
                    await pg.add_style_tag(content=".mobile-bar{display:none !important} body{padding-bottom:0 !important}")
                await pg.screenshot(path=f"{OUT}/{name}-{label}.png", full_page=True)
                ov = await pg.evaluate("document.documentElement.scrollWidth - document.documentElement.clientWidth")
                if ov: print("OVERFLOW", name, label, ov)
            await ctx.close()
        await b.close()
    print("done")
asyncio.run(main())
