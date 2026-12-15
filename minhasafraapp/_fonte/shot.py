import sys,asyncio
from playwright.async_api import async_playwright
async def main(html,out):
    async with async_playwright() as p:
        b=await p.chromium.launch()
        pg=await b.new_page(viewport={'width':1200,'height':2000})
        await pg.goto('file://'+html); await pg.wait_for_timeout(500)
        for el in await pg.query_selector_all('.s'):
            i=await el.get_attribute('id'); await el.screenshot(path=f'{out}/{i}.png')
        await b.close()
asyncio.run(main(sys.argv[1],sys.argv[2]))
