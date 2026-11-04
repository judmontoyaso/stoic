import os
import sys
import time
from playwright.sync_api import sync_playwright

if sys.stdout and hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", line_buffering=True)

HERE = os.path.dirname(os.path.abspath(__file__))
state_path = os.path.join(HERE, ".browser_profile", "tiktok_state.json")

with sync_playwright() as p:
    browser = p.chromium.launch(
        headless=True,
        args=["--disable-blink-features=AutomationControlled"]
    )
    context = browser.new_context(
        storage_state=state_path,
        viewport={'width': 1280, 'height': 900},
        user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36"
    )
    page = context.new_page()
    page.goto('https://www.tiktok.com/tiktokstudio/content', wait_until='commit', timeout=30000)
    time.sleep(6)

    # 1. Obtener lista completa de posts
    rows = page.locator("div[role='row'], table tr, .table-row, .post-item")
    print(f"Total filas encontradas: {rows.count()}")
    for i in range(min(rows.count(), 15)):
        txt = rows.nth(i).inner_text().strip().replace('\n', ' | ')
        print(f"[{i}] {txt}")

    # 2. Revisar si hay pestañas superiores (ej: Videos, Fotos, Borradores)
    tabs = page.locator("div[role='tab'], .tab-item, a[href*='content']")
    print(f"\nPestañas de contenido ({tabs.count()}):")
    for i in range(tabs.count()):
        print(f" - Tab: {tabs.nth(i).inner_text().strip()}")

    # 3. Notificaciones
    page.goto('https://www.tiktok.com/tiktokstudio', wait_until='commit', timeout=30000)
    time.sleep(5)
    page.screenshot(path=os.path.join(HERE, "tt_studio_home.png"))
    print("Guardada captura en tt_studio_home.png")

    browser.close()
