import asyncio
from playwright.async_api import async_playwright

async def check():
    async with async_playwright() as p:
        b = await p.chromium.launch(headless=True)
        ctx = await b.new_context(storage_state='automation/.browser_profile/tiktok_state.json')
        page = await ctx.new_page()
        await page.goto('https://www.tiktok.com/tiktokstudio/content', timeout=30000)
        await page.wait_for_timeout(5000)
        await page.screenshot(path='automation/tiktok_studio_content.png')
        
        # Print table / list items
        rows = page.locator('div[role="row"], tr, .table-row')
        print(f"Rows count: {await rows.count()}")
        body_text = await page.locator('body').inner_text()
        lines = [line.strip() for line in body_text.splitlines() if line.strip()]
        for line in lines[:35]:
            print("  ", line.encode('ascii', 'replace').decode('ascii'))
        await b.close()

if __name__ == '__main__':
    asyncio.run(check())
