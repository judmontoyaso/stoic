import os
import sys
import time
from playwright.sync_api import sync_playwright

if sys.stdout and hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", line_buffering=True)

HERE = os.path.dirname(os.path.abspath(__file__))
tt_state = os.path.join(HERE, ".browser_profile", "tiktok_state.json")

print("🔍 [AUDITORÍA DETALLADA DE TIKTOK]")
with sync_playwright() as p:
    browser = p.chromium.launch(headless=True, args=["--disable-blink-features=AutomationControlled"])
    context = browser.new_context(
        storage_state=tt_state,
        viewport={'width': 1280, 'height': 1000},
        user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36"
    )
    page = context.new_page()
    page.add_init_script("Object.defineProperty(navigator, 'webdriver', {get: () => undefined})")

    # 1. Creator Center Content
    print("1. Cargando Creator Center Content...")
    page.goto("https://www.tiktok.com/creator-center/content", wait_until="domcontentloaded", timeout=35000)
    time.sleep(6)
    page.screenshot(path=os.path.join(HERE, "audit_tt_creator_detail.png"))

    # Intentar leer filas de la tabla de contenido
    rows = page.locator("tr, div[role='row'], div.creator-table-row").all()
    print(f"Filas de tabla encontradas: {len(rows)}")

    # 2. Perfil público
    print("2. Cargando perfil público @stoicom.app...")
    page.goto("https://www.tiktok.com/@stoicom.app", wait_until="domcontentloaded", timeout=35000)
    time.sleep(5)
    page.screenshot(path=os.path.join(HERE, "audit_tt_profile_detail.png"))

    browser.close()

print("✅ Auditoría detallada de TikTok finalizada.")
