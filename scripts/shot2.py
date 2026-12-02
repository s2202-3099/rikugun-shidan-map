import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--use-gl=swiftshader','--enable-webgl','--ignore-gpu-blocklist'])
        pg=await b.new_page(viewport={'width':1300,'height':860})
        errs=[];pg.on('pageerror',lambda e:errs.append(str(e)));pg.on('console',lambda m:errs.append(m.text) if m.type=='error' else None)
        await pg.goto('file:///home/claude/work/site/index.html');await pg.wait_for_timeout(700)
        for t in [0,75,86,129,158,167]:
            await pg.evaluate(f"(()=>{{const s=document.getElementById('slider');s.value={t};s.dispatchEvent(new Event('input'))}})()")
            await pg.wait_for_timeout(200);await pg.screenshot(path=f'/home/claude/shots/fr_{t}.png')
        await pg.click('nav button[data-v=cube]');await pg.wait_for_timeout(1500)
        await pg.screenshot(path='/home/claude/shots/fr_cube.png')
        print(errs)
        await b.close()
asyncio.run(main())
