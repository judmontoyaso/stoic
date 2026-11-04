import os
import sys
import time
from playwright.sync_api import sync_playwright

if sys.stdout and hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", line_buffering=True)

HERE = os.path.dirname(os.path.abspath(__file__))
state_path = os.path.join(HERE, ".browser_profile", "instagram_state.json")

print("[Instagram] Inspeccionando pantalla 'Confirm you're human'...")

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    context = browser.new_context(
        storage_state=state_path,
        viewport={'width': 1280, 'height': 850},
        user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122.0.0.0 Safari/537.36"
    )
    page = context.new_page()
    page.goto("https://www.instagram.com/stoicomapp/", wait_until="networkidle", timeout=30000)
    time.sleep(3)

    print("URL actual:", page.url)
    btn = page.locator("button").first
    print("Botón encontrado:", btn.inner_text() if btn.count() else "Ninguno")
    if btn.count():
        btn.click()
        time.sleep(6)
        page.screenshot(path=os.path.join(HERE, "ig_after_click_continue.png"))
        print("Nueva URL:", page.url)
        print("Texto visible:", page.inner_text("body")[:300].replace("\n", " "))
        context.storage_state(path=state_path)

    browser.close()
