import asyncio
import os
import sys
from playwright.async_api import async_playwright

if sys.stdout and hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", line_buffering=True)

HERE = os.path.dirname(os.path.abspath(__file__))
state_path = os.path.join(HERE, ".browser_profile", "tiktok_state.json")
video_path = os.path.abspath(os.path.join(HERE, "output", "lote_21_30", "dia_21", "stoicom_dia_21.mp4"))

async def inspect():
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
        
        fi = page.locator("input[type='file']").first
        if not await fi.count():
            for f in page.frames:
                candidate = f.locator("input[type='file']").first
                if await candidate.count():
                    fi = candidate
                    break
                    
        print("Uploading dia_21...")
        await fi.set_input_files(video_path)
        
        for i in range(25): # up to 75s
            await page.wait_for_timeout(3000)
            post_btn = page.locator("button:has-text('Post'), button:has-text('Publicar')").filter(has_not_text="schedule").last
            is_en = await post_btn.is_enabled() if await post_btn.count() else False
            
            body = await page.locator("body").inner_text()
            lines = [l.strip() for l in body.splitlines() if l.strip()]
            interesting = [l for l in lines if any(k in l.lower() for k in ["%", "upload", "check", "error", "fail", "invalid", "requir", "warn", "copyright", "music"])]
            
            clean_int = [x.encode('ascii', 'replace').decode('ascii') for x in interesting]
            print(f"[{(i+1)*3}s] Post enabled={is_en} | Lines: {clean_int[:4]}")
            
            if is_en:
                print(f"🎉 Post button enabled at {(i+1)*3}s!")
                break
                
        await page.screenshot(path="automation/tt_inspect_dia_21.png")
        await b.close()

if __name__ == "__main__":
    asyncio.run(inspect())
