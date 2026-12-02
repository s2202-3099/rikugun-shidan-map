import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch()
        pg=await b.new_page(viewport={'width':1300,'height':900})
        errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
        await pg.goto('file:///home/claude/work/site/index.html');await pg.wait_for_timeout(800)
        await pg.click('nav button[data-v=list]');await pg.fill('#q','第2師団');await pg.wait_for_timeout(300)
        await pg.click('#divList li button');await pg.wait_for_timeout(400)
        await pg.click('#sBody button.tag.ev');await pg.wait_for_timeout(500)
        print(await pg.evaluate("()=>[document.getElementById('sName').textContent,document.querySelector('#sBody h3').textContent]"))
        # from the ops list too
        await pg.click('.seg button[data-m=ops]');await pg.wait_for_timeout(300)
        await pg.click('#divList li:nth-child(5) button');await pg.wait_for_timeout(400)
        print(await pg.evaluate("()=>[document.getElementById('sName').textContent,document.querySelector('#sBody h3').textContent]"))
        # back to a unit from the event, then move the slider
        await pg.click('#sBody #cluster button');await pg.wait_for_timeout(400)
        await pg.evaluate("()=>{const s=document.querySelector('input[type=range]');s.value=150;s.dispatchEvent(new Event('input',{bubbles:true}))}");await pg.wait_for_timeout(300)
        print(await pg.evaluate("()=>[document.getElementById('sName').textContent,document.querySelector('#sBody h3').textContent]"))
        print(errs)
        await b.close()
asyncio.run(main())
