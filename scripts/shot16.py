import asyncio,sys
from playwright.async_api import async_playwright
async def setT(pg,t):
    await pg.evaluate(f"()=>{{const s=document.querySelector('input[type=range]');s.value={t};s.dispatchEvent(new Event('input',{{bubbles:true}}))}}");await pg.wait_for_timeout(400)
async def main():
    tag=sys.argv[1]
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--use-gl=swiftshader','--enable-webgl','--ignore-gpu-blocklist'])
        pg=await b.new_page(viewport={'width':390,'height':844},device_scale_factor=2,is_mobile=True,has_touch=True)
        errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
        await pg.goto('file:///home/claude/work/site/index.html');await pg.wait_for_timeout(900)
        await setT(pg,160); await pg.screenshot(path=f'/home/claude/shots/m_{tag}_1.png')
        await pg.click('nav button[data-v=cube]');await pg.wait_for_timeout(1500)
        await pg.screenshot(path=f'/home/claude/shots/m_{tag}_2.png')
        print(errs)
        await b.close()
asyncio.run(main())
