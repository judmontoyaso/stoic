import os
import sys
import time
from playwright.sync_api import sync_playwright

if sys.stdout and hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", line_buffering=True)

HERE = os.path.dirname(os.path.abspath(__file__))
state_path = os.path.join(HERE, ".browser_profile", "tiktok_state.json")

print("🔍 [TikTok Audit] Revisando métricas y estado en TikTok Creator Center...")

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True, args=["--disable-blink-features=AutomationControlled"])
    context = browser.new_context(
        storage_state=state_path,
        viewport={'width': 1280, 'height': 850},
        user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36"
    )
    page = context.new_page()
    page.add_init_script("Object.defineProperty(navigator, 'webdriver', {get: () => undefined})")

    # 1. Creator Center Content list
    page.goto("https://www.tiktok.com/creator-center/content", wait_until="domcontentloaded", timeout=30000)
    time.sleep(5)
    page.screenshot(path=os.path.join(HERE, "audit_tiktok_creator.png"))

    rows = page.locator("tr, div[role='row']").all()
    print(f"Filas encontradas en tabla de videos: {len(rows)}")

    # 2. Public profile check
    page.goto("https://www.tiktok.com/@stoicom.app", wait_until="domcontentloaded", timeout=30000)
    time.sleep(4)
    page.screenshot(path=os.path.join(HERE, "audit_tiktok_profile.png"))

    browser.close()
    print("✅ TikTok Audit completado.")
