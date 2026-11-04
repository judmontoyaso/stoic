import asyncio
from playwright.async_api import async_playwright

async def check():
    async with async_playwright() as p:
        b = await p.chromium.launch(headless=True)
        ctx = await b.new_context(storage_state='automation/.browser_profile/instagram_state.json')
        page = await ctx.new_page()
        await page.goto('https://www.instagram.com/stoicomapp/', wait_until='networkidle')
        await page.wait_for_timeout(3000)
        
        # Header text
        header_text = await page.locator('header').inner_text()
        print('=== HEADER STATS ===')
        for line in header_text.splitlines():
            if line.strip():
                print(' ', line.strip().encode('ascii', 'replace').decode('ascii'))
        
        # Post links
        links = await page.locator('main a[href*="/p/"], main a[href*="/reel/"]').evaluate_all('els => els.map(e => e.getAttribute("href"))')
        print(f'=== POSTS FOUND ON GRID: {len(links)} ===')
        for l in links[:6]:
            print(' ', l)
        
        await b.close()

if __name__ == '__main__':
    asyncio.run(check())
