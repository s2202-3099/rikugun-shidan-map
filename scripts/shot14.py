import asyncio
from playwright.async_api import async_playwright
async def setT(pg,t):
    await pg.evaluate(f"()=>{{const s=document.querySelector('input[type=range]');s.value={t};s.dispatchEvent(new Event('input',{{bubbles:true}}))}}");await pg.wait_for_timeout(400)
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--use-gl=swiftshader','--enable-webgl','--ignore-gpu-blocklist'])
        pg=await b.new_page(viewport={'width':1300,'height':900})
        errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
        await pg.goto('file:///home/claude/work/site/index.html');await pg.wait_for_timeout(900)
        await setT(pg,120); await pg.screenshot(path='/home/claude/shots/q_1941.png')
        await setT(pg,167); await pg.screenshot(path='/home/claude/shots/q_1945.png')
        # select 32nd division
        await pg.click('nav button[data-v=list]');await pg.fill('#q','第32師団');await pg.wait_for_timeout(300)
        await pg.click('#divList li button');await pg.wait_for_timeout(400)
        await pg.click('nav button[data-v=map]');await setT(pg,152);await pg.wait_for_timeout(300)
        await pg.screenshot(path='/home/claude/shots/q_32.png')
        await pg.keyboard.press('Escape');await pg.click('nav button[data-v=cube]');await pg.wait_for_timeout(1500)
        await pg.evaluate("()=>document.getElementById('pillClear').click()");await setT(pg,160);await pg.wait_for_timeout(800)
        await pg.screenshot(path='/home/claude/shots/q_cube.png')
        print(errs)
        await b.close()
asyncio.run(main())
