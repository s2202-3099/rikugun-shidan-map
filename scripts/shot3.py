import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--use-gl=swiftshader','--enable-webgl','--ignore-gpu-blocklist'])
        for name,vp in [('m',{'width':390,'height':800}),('d',{'width':1300,'height':860})]:
            pg=await b.new_page(viewport=vp)
            errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
            await pg.goto('file:///home/claude/work/site/index.html');await pg.wait_for_timeout(700)
            await pg.mouse.move(vp['width']/2,vp['height']/2)
            for _ in range(4): await pg.mouse.wheel(0,250); await pg.wait_for_timeout(100)
            await pg.wait_for_timeout(300);await pg.screenshot(path=f'/home/claude/shots/land_{name}.png')
            await pg.click('nav button[data-v=cube]');await pg.wait_for_timeout(1500);await pg.screenshot(path=f'/home/claude/shots/land_{name}_cube.png')
            print(name,errs)
        await b.close()
asyncio.run(main())
