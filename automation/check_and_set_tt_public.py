import asyncio
from playwright.async_api import async_playwright

async def check():
    async with async_playwright() as p:
        b = await p.chromium.launch(headless=True)
        ctx = await b.new_context(storage_state='automation/.browser_profile/tiktok_state.json')
        page = await ctx.new_page()
        await page.goto('https://www.tiktok.com/tiktokstudio/content', timeout=30000)
        await page.wait_for_timeout(5000)
        
        body_text = await page.locator('body').inner_text()
        print("Under review?", "under review" in body_text.lower())
        
        # Look for privacy dropdowns or buttons
        buttons = page.locator('button, div[class*="select"], div[class*="dropdown"]')
        print(f"Total interactive elements: {await buttons.count()}")
        
        # Look specifically for 'Only me'
        only_me = page.locator("text='Only me'")
        count_only_me = await only_me.count()
        print(f"Found 'Only me': {count_only_me}")
        if count_only_me > 0:
            print("Clicking first 'Only me'...")
            try:
                await only_me.first.click(timeout=5000)
                await page.wait_for_timeout(1500)
                await page.screenshot(path='automation/tiktok_privacy_dropdown_clicked.png')
                
                # Check for Everyone option
                everyone = page.locator("text='Everyone', text='Todos', text='Público'")
                print(f"Found 'Everyone' options: {await everyone.count()}")
                if await everyone.count():
                    await everyone.first.click()
                    await page.wait_for_timeout(2000)
                    confirm_btn = page.locator("button:has-text('Confirm'), button:has-text('Update')").first
                    if await confirm_btn.count():
                        await confirm_btn.click()
                        await page.wait_for_timeout(2000)
                    print("Switched privacy to Everyone successfully!")
            except Exception as e:
                print(f"Could not change privacy yet: {e}")
                
        await page.screenshot(path='automation/tiktok_studio_latest_status.png')
        await b.close()

if __name__ == '__main__':
    asyncio.run(check())
