import os
import sys
import time
from playwright.sync_api import sync_playwright

if sys.stdout and hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", line_buffering=True)

HERE = os.path.dirname(os.path.abspath(__file__))
tt_state = os.path.join(HERE, ".browser_profile", "tiktok_state.json")
ig_state = os.path.join(HERE, ".browser_profile", "instagram_state.json")

print("🔍 [Discovery Test] Probando páginas de hashtags e interacción...")

with sync_playwright() as p:
    # 1. Instagram Explore / Tag
    print("\n--- 1. INSTAGRAM EXPLORE ---")
    b_ig = p.chromium.launch(headless=True)
    c_ig = b_ig.new_context(storage_state=ig_state, viewport={'width': 1280, 'height': 850})
    page_ig = c_ig.new_page()
    
    ig_url = "https://www.instagram.com/explore/tags/oratoria/"
    print(f"Navegando a {ig_url}...")
    page_ig.goto(ig_url, wait_until="domcontentloaded", timeout=30000)
    time.sleep(4)
    page_ig.screenshot(path=os.path.join(HERE, "ig_tag_oratoria.png"))
    
    post_links = page_ig.locator("a[href*='/p/'], a[href*='/reel/']").all()
    print(f"Instagram posts encontrados en #oratoria: {len(post_links)}")
    for l in post_links[:5]:
        print("  -", l.get_attribute("href"))
    b_ig.close()

    # 2. TikTok Tag
    print("\n--- 2. TIKTOK HASHTAG ---")
    b_tt = p.chromium.launch(headless=True, args=["--disable-blink-features=AutomationControlled"])
    c_tt = b_tt.new_context(storage_state=tt_state, viewport={'width': 1280, 'height': 850})
    page_tt = c_tt.new_page()
    page_tt.add_init_script("Object.defineProperty(navigator, 'webdriver', {get: () => undefined})")
    
    tt_url = "https://www.tiktok.com/tag/oratoria"
    print(f"Navegando a {tt_url}...")
    page_tt.goto(tt_url, wait_until="domcontentloaded", timeout=30000)
    time.sleep(5)
    page_tt.screenshot(path=os.path.join(HERE, "tt_tag_oratoria.png"))
    
    tt_links = page_tt.locator("a[href*='/video/']").all()
    print(f"TikTok videos encontrados en #oratoria: {len(tt_links)}")
    for l in tt_links[:5]:
        print("  -", l.get_attribute("href"))
    b_tt.close()

print("\n🏁 Auditoría de descubrimiento finalizada.")
