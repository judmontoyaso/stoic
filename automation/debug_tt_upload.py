import asyncio
import os
from playwright.async_api import async_playwright

HERE = os.path.dirname(os.path.abspath(__file__))
state_path = os.path.join(HERE, ".browser_profile", "tiktok_state.json")
video_path = os.path.abspath(os.path.join(HERE, "output", "lote_21_30", "dia_21", "stoicom_dia_21.mp4"))

async def test():
    async with async_playwright() as p:
        b = await p.chromium.launch(
            headless=True,
            args=["--disable-blink-features=AutomationControlled"]
        )
        ctx = await b.new_context(
            storage_state=state_path,
            viewport={'width': 1280, 'height': 900},
            user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36"
        )
        page = await ctx.new_page()
        await page.goto("https://www.tiktok.com/tiktokstudio/upload", timeout=45000)
        await page.wait_for_timeout(4000)
        
        fi = None
        for i in range(15):
            candidate = page.locator("input[type='file']").first
            if await candidate.count():
                fi = candidate
                break
            for f in page.frames:
                candidate = f.locator("input[type='file']").first
                if await candidate.count():
                    fi = candidate
                    break
            if fi:
                break
            await page.wait_for_timeout(1000)
            
        print("Found file input:", fi is not None)
        if not fi:
            await b.close()
            return
            
        print("Attaching video...")
        await fi.set_input_files(video_path)
        
        for s in range(1, 20):
            await page.wait_for_timeout(2000)
            body = await page.locator("body").inner_text()
            matches = [line.strip() for line in body.splitlines() if any(k in line.lower() for k in ["upload", "%", "post", "edit video", "cover", "uploaded"])]
            print(f"[{s*2}s] Status lines:", matches[:5])
            
            # Check buttons
            post_btns = page.locator("button:has-text('Post'), button:has-text('Publicar')").filter(has_not_text="schedule")
            count = await post_btns.count()
            if count:
                for idx in range(count):
                    btn = post_btns.nth(idx)
                    is_vis = await btn.is_visible()
                    is_en = await btn.is_enabled()
                    txt = await btn.inner_text()
                    if is_vis:
                        print(f"   Button #{idx} '{txt}': visible={is_vis}, enabled={is_en}")
                        if is_en:
                            print("   SUCCESS! Post button enabled at", s*2, "seconds")
                            await b.close()
                            return
        await page.screenshot(path="automation/debug_upload_state.png")
        await b.close()

if __name__ == "__main__":
    asyncio.run(test())
