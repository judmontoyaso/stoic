import os
import sys
import time
from playwright.sync_api import sync_playwright

if sys.stdout and hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", line_buffering=True)

HERE = os.path.dirname(os.path.abspath(__file__))
state_path = os.path.join(HERE, ".browser_profile", "instagram_state.json")

print("📱 [Instagram] Configurando país Colombia (+57) y número 3015386556...")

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

    # Si hay botón Continue inicial
    continue_btn = page.locator("div[role='button']:has-text('Continue'), button:has-text('Continue')").first
    if continue_btn.count():
        print("Clic en Continue...")
        continue_btn.click()
        time.sleep(3)

    # 1. Clic en el botón del país actual (ej. AD +376 o US +1)
    country_btn = page.locator("div[role='button']").filter(has_text="+").first
    if not country_btn.count():
        country_btn = page.locator("text='+'").locator("xpath=..")
    
    print(f"Abriendo selector de país...")
    country_btn.click()
    time.sleep(2)

    # 2. Buscar 'Colombia' en el buscador
    search_input = page.locator("input[placeholder='Search'], input[aria-label='Search']").first
    if search_input.count():
        print("Buscando 'Colombia'...")
        search_input.click()
        search_input.fill("Colombia")
        time.sleep(2)
        page.screenshot(path=os.path.join(HERE, "ig_search_colombia.png"))

    # 3. Clic exacto en Colombia
    colombia_row = page.locator("div:has-text('Colombia')").last
    print("Haciendo clic en opción Colombia...")
    colombia_row.click()
    time.sleep(2)

    # 4. Rellenar número 3015386556
    phone_input = page.locator("input[type='tel'], input[placeholder*='Phone']").first
    print("Rellenando número 3015386556...")
    phone_input.click()
    phone_input.fill("")
    phone_input.fill("3015386556")
    time.sleep(1)

    page.screenshot(path=os.path.join(HERE, "ig_colombia_ready.png"))

    # 5. Clic en Send code
    send_btn = page.locator("div[role='button']:has-text('Send code'), button:has-text('Send code')").first
    if send_btn.count():
        print("Haciendo clic en 'Send code'...")
        send_btn.click()
        time.sleep(7)
        page.screenshot(path=os.path.join(HERE, "ig_code_screen_final.png"))
        print("Texto en pantalla:", page.inner_text("body")[:300].replace("\n", " "))
        context.storage_state(path=state_path)

    browser.close()
    print("🏁 Código solicitado a Colombia (+57).")
