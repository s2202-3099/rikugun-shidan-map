import asyncio
from playwright.async_api import async_playwright
async def setT(pg,t):
    await pg.evaluate(f"()=>{{const s=document.querySelector('input[type=range]');s.value={t};s.dispatchEvent(new Event('input',{{bubbles:true}}))}}");await pg.wait_for_timeout(400)
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--use-gl=swiftshader','--enable-webgl','--ignore-gpu-blocklist'])
        pg=await b.new_page(viewport={'width':1300,'height':900},device_scale_factor=2)
        errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
        await pg.goto('file:///home/claude/work/site/index.html');await pg.wait_for_timeout(900)
        await pg.evaluate("()=>document.getElementById('legend').open=false")
        await pg.click('nav button[data-v=cube]');await pg.wait_for_timeout(1500)
        await setT(pg,165)
        await pg.mouse.move(700,330)
        for i in range(6): await pg.mouse.wheel(0,-200);await pg.wait_for_timeout(100)
        await pg.wait_for_timeout(600)
        await pg.screenshot(path='/home/claude/shots/q_cube2.png')
        # 2D zoom on Kanto 1945-07
        await pg.click('nav button[data-v=map]');await setT(pg,166)
        for i in range(8): await pg.mouse.move(760,250);await pg.mouse.wheel(0,-250);await pg.wait_for_timeout(80)
        await pg.wait_for_timeout(500)
        await pg.screenshot(path='/home/claude/shots/q_map_zoom.png')
        print(errs)
        await b.close()
asyncio.run(main())
