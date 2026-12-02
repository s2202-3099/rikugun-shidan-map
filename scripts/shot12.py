import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--use-gl=swiftshader','--enable-webgl','--ignore-gpu-blocklist'])
        pg=await b.new_page(viewport={'width':1300,'height':900})
        errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
        await pg.goto('file:///home/claude/work/site/index.html');await pg.wait_for_timeout(900)
        await pg.click('nav button[data-v=list]');await pg.wait_for_timeout(200)
        await pg.fill('#q','騎兵第4');await pg.wait_for_timeout(200);await pg.click('#divList li button');await pg.wait_for_timeout(300)
        await pg.screenshot(path='/home/claude/shots/a_cav4.png')
        await pg.click('#close');await pg.fill('#q','第8砲兵司令部');await pg.wait_for_timeout(200);await pg.click('#divList li button');await pg.wait_for_timeout(300)
        await pg.screenshot(path='/home/claude/shots/a_art3.png')
        await pg.click('#close');await pg.fill('#q','旅団');await pg.wait_for_timeout(200)
        await pg.fill('#q','独立戦車');await pg.wait_for_timeout(200)
        await pg.screenshot(path='/home/claude/shots/a_list.png')
        await pg.fill('#q','');
        await pg.click('nav button[data-v=map]');await pg.wait_for_timeout(300)
        # set time to 1945-07 (t=166) via slider
        await pg.evaluate("()=>{const s=document.querySelector('input[type=range]');if(s){s.value=166;s.dispatchEvent(new Event('input',{bubbles:true}))}}");await pg.wait_for_timeout(500)
        await pg.screenshot(path='/home/claude/shots/a_map45.png')
        await pg.evaluate("()=>{const s=document.querySelector('input[type=range]');if(s){s.value=85;s.dispatchEvent(new Event('input',{bubbles:true}))}}");await pg.wait_for_timeout(500)
        await pg.screenshot(path='/home/claude/shots/a_map38.png')
        await pg.click('nav button[data-v=cube]');await pg.wait_for_timeout(1500);await pg.screenshot(path='/home/claude/shots/a_cube.png')
        print(errs)
        await b.close()
asyncio.run(main())
