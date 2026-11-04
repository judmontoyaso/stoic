import os
import sys
import time
from playwright.sync_api import sync_playwright

if sys.stdout and hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", line_buffering=True)

HERE = os.path.dirname(os.path.abspath(__file__))
state_path = os.path.join(HERE, ".browser_profile", "tiktok_state.json")

print("🎯 [TikTok Hunter] Probando interacción orgánica con audiencia de #oratoria...")

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True, args=["--disable-blink-features=AutomationControlled"])
    context = browser.new_context(
        storage_state=state_path,
        viewport={'width': 1280, 'height': 850},
        user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36"
    )
    page = context.new_page()
    page.add_init_script("Object.defineProperty(navigator, 'webdriver', {get: () => undefined})")

    # Búsqueda de creadores de oratoria
    page.goto("https://www.tiktok.com/search/user?q=oratoria", wait_until="domcontentloaded", timeout=30000)
    time.sleep(4)

    page.screenshot(path=os.path.join(HERE, "tiktok_users_search.png"))

    # Buscar botones de Follow
    follow_btns = page.locator("button:has-text('Follow')").all()
    print(f"Botones de Follow encontrados: {len(follow_btns)}")

    followed = 0
    for btn in follow_btns[:3]:
        text = btn.inner_text().strip()
        if text == "Follow":
            print("Haciendo follow orgánico...")
            btn.click()
            followed += 1
            time.sleep(3)

    print(f"✅ Follows completados: {followed}")
    page.screenshot(path=os.path.join(HERE, "tiktok_after_follows.png"))
    context.storage_state(path=state_path)
    browser.close()
