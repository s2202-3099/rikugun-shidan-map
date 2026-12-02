import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch()
        for w,h,n in((1300,900,'d'),(390,844,'m')):
            pg=await b.new_page(viewport={'width':w,'height':h},device_scale_factor=2)
            await pg.goto('file:///home/claude/work/site/index.html');await pg.wait_for_timeout(800)
            await pg.evaluate("()=>{const s=document.querySelector('input[type=range]');s.value=130;s.dispatchEvent(new Event('input',{bubbles:true}))}")
            await pg.click('nav button[data-v=org]');await pg.wait_for_timeout(300)
            await pg.evaluate("()=>document.querySelector('[data-ihq]').click()");await pg.wait_for_timeout(400)
            await pg.screenshot(path=f'/home/claude/shots/ihq_{n}.png')
            await pg.close()
        await b.close()
asyncio.run(main())
