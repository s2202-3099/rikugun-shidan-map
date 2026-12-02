import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--use-gl=swiftshader','--enable-webgl','--ignore-gpu-blocklist'])
        pg=await b.new_page(viewport={'width':1300,'height':860})
        errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
        await pg.goto('file:///home/claude/work/site/index.html');await pg.wait_for_timeout(700)
        await pg.evaluate("(()=>{const s=document.getElementById('slider');s.value=158;s.dispatchEvent(new Event('input'))})()")
        await pg.mouse.move(628,520)
        for _ in range(9): await pg.mouse.wheel(0,-300); await pg.wait_for_timeout(60)
        await pg.wait_for_timeout(300);await pg.screenshot(path='/home/claude/shots/zoom.png')
        for _ in range(3): await pg.click('#speed')
        print(await pg.inner_text('#speed'),errs)
        await b.close()
asyncio.run(main())
