import asyncio
from playwright.async_api import async_playwright

async def check():
    async with async_playwright() as p:
        b = await p.chromium.launch(headless=True)
        ctx = await b.new_context(storage_state='automation/.browser_profile/tiktok_state.json')
        page = await ctx.new_page()
        await page.goto('https://www.tiktok.com/@stoicom.app', timeout=30000)
        await page.wait_for_timeout(4000)
        await page.screenshot(path='automation/tiktok_profile_carrusel.png')
        
        items = page.locator('div[data-e2e="user-post-item"]')
        count = await items.count()
        print(f"Total post items on profile: {count}")
        for i in range(min(count, 3)):
            link = items.nth(i).locator('a').first
            href = await link.get_attribute('href')
            desc = await items.nth(i).inner_text()
            print(f"Post {i+1}: {href}")
            print(f"  Snippet: {desc.replace(chr(10), ' ')[:70]}")
        await b.close()

if __name__ == '__main__':
    asyncio.run(check())
