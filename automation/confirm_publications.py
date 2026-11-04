import asyncio
import os
from playwright.async_api import async_playwright

HERE = os.path.dirname(os.path.abspath(__file__))
ig_state = os.path.join(HERE, ".browser_profile", "instagram_state.json")
tt_state = os.path.join(HERE, ".browser_profile", "tiktok_state.json")

async def verify_all():
    async with async_playwright() as p:
        b = await p.chromium.launch(headless=True)
        
        # 1. Instagram Reel Direct Page
        print("1. Verificando Reel de Instagram...")
        ctx_ig = await b.new_context(storage_state=ig_state, viewport={'width': 1280, 'height': 850})
        page_ig = await ctx_ig.new_page()
        await page_ig.goto("https://www.instagram.com/stoicomapp/reel/DfIqBUqh-rV/", wait_until="networkidle", timeout=30000)
        await page_ig.wait_for_timeout(3000)
        await page_ig.screenshot(path=os.path.join(HERE, "confirm_ig_reel_live.png"))
        print("   Captura guardada: confirm_ig_reel_live.png")
        
        # 2. Instagram Profile
        print("2. Verificando Perfil de Instagram...")
        await page_ig.goto("https://www.instagram.com/stoicomapp/", wait_until="networkidle", timeout=30000)
        await page_ig.wait_for_timeout(3000)
        header_text = await page_ig.locator("header").inner_text()
        first_line = header_text.replace("\n", " | ")
        print("   Header IG:", first_line[:120].encode('ascii', 'replace').decode('ascii'))
        await page_ig.screenshot(path=os.path.join(HERE, "confirm_ig_profile_live.png"))
        await ctx_ig.close()
        
        # 3. TikTok Studio Content
        print("3. Verificando TikTok Studio Content...")
        ctx_tt = await b.new_context(storage_state=tt_state, viewport={'width': 1280, 'height': 850})
        page_tt = await ctx_tt.new_page()
        await page_tt.goto("https://www.tiktok.com/tiktokstudio/content", wait_until="commit", timeout=40000)
        await page_tt.wait_for_timeout(5000)
        body_tt = await page_tt.locator("body").inner_text()
        print("   Líneas relevantes en TikTok Content:")
        for line in body_tt.splitlines()[:25]:
            if any(k in line.lower() for k in ["interrump", "marcador", "21", "oct 30", "everyone", "only me", "views"]):
                print("     ->", line.strip().encode('ascii', 'replace').decode('ascii'))
        await page_tt.screenshot(path=os.path.join(HERE, "confirm_tiktok_studio_live.png"))
        
        # 4. TikTok Public Profile
        print("4. Verificando Perfil Público de TikTok...")
        await page_tt.goto("https://www.tiktok.com/@stoicom.app", wait_until="commit", timeout=40000)
        await page_tt.wait_for_timeout(5000)
        await page_tt.screenshot(path=os.path.join(HERE, "confirm_tiktok_profile_live.png"))
        await ctx_tt.close()
        
        await b.close()
        print("Verificación completada.")

if __name__ == "__main__":
    asyncio.run(verify_all())
