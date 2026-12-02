import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--use-gl=swiftshader','--enable-webgl','--ignore-gpu-blocklist'])
        pg=await b.new_page(viewport={'width':1300,'height':900})
        errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
        await pg.goto('file:///home/claude/work/site/index.html');await pg.wait_for_timeout(900)
        await pg.click('nav button[data-v=list]');await pg.click('.seg button[data-m=ops]');await pg.wait_for_timeout(300)
        await pg.screenshot(path='/home/claude/shots/ops2.png')
        print(await pg.evaluate("()=>document.querySelectorAll('#divList li').length"))
        await pg.click('nav button[data-v=map]');await pg.evaluate("()=>{const s=document.querySelector('input[type=range]');s.value=83;s.dispatchEvent(new Event('input',{bubbles:true}))}");await pg.wait_for_timeout(500)
        await pg.screenshot(path='/home/claude/shots/ops2_map.png')
        print(errs)
        await b.close()
asyncio.run(main())
