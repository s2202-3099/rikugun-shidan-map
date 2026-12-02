import asyncio
from playwright.async_api import async_playwright
async def setT(pg,t):
    await pg.evaluate(f"()=>{{const s=document.querySelector('input[type=range]');s.value={t};s.dispatchEvent(new Event('input',{{bubbles:true}}))}}");await pg.wait_for_timeout(400)
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--use-gl=swiftshader','--enable-webgl','--ignore-gpu-blocklist'])
        pg=await b.new_page(viewport={'width':390,'height':844},device_scale_factor=2,is_mobile=True,has_touch=True)
        errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
        await pg.goto('file:///home/claude/work/site/index.html');await pg.wait_for_timeout(900)
        await setT(pg,163); await pg.screenshot(path='/home/claude/shots/m_c_1.png')
        await pg.evaluate("()=>document.querySelector('.chip.lay').click()");await pg.wait_for_timeout(300)
        await pg.screenshot(path='/home/claude/shots/m_c_2.png')
        await pg.evaluate("()=>document.querySelector('.chip.lay').click()")
        await pg.evaluate("()=>document.querySelector('.chip.act').click()");await pg.wait_for_timeout(400)
        await pg.screenshot(path='/home/claude/shots/m_c_3.png')
        await pg.evaluate("()=>document.querySelector('.chip.act').click()");await pg.wait_for_timeout(300)
        print(await pg.evaluate("()=>[...document.querySelectorAll('#layers input')].map(x=>x.checked)"))
        await pg.evaluate("()=>document.getElementById('qwrap').click()");await pg.wait_for_timeout(300)
        await pg.screenshot(path='/home/claude/shots/m_c_4.png',clip={'x':0,'y':50,'width':390,'height':260})
        await pg.click('nav button[data-v=cube]');await pg.wait_for_timeout(1500)
        print(errs)
        await b.close()
asyncio.run(main())
