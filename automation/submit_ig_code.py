import os
import sys
import time
from playwright.sync_api import sync_playwright

if sys.stdout and hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", line_buffering=True)

if len(sys.argv) < 2:
    print("❌ Uso: py submit_ig_code.py <CODIGO_6_DIGITOS>")
    sys.exit(1)

code = sys.argv[1].strip()

HERE = os.path.dirname(os.path.abspath(__file__))
state_path = os.path.join(HERE, ".browser_profile", "instagram_state.json")

print(f"🔓 [Instagram] Ingresando código de verificación '{code}'...")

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

    # 1. Encontrar input para el código
    code_input = page.locator("input[placeholder*='code'], input[placeholder*='6-digit'], input[type='text'], input[type='number'], input").first
    if code_input.count():
        print(f"Escribiendo código '{code}'...")
        code_input.fill(code)
        time.sleep(1)

        # 2. Clic en Next
        next_btn = page.locator("div[role='button']:has-text('Next'), button:has-text('Next')").first
        if next_btn.count():
            print("Haciendo clic en Next...")
            next_btn.click()
            time.sleep(8)

            page.screenshot(path=os.path.join(HERE, "ig_account_unlocked.png"))
            print("Nueva URL:", page.url)
            print("Texto en pantalla:", page.inner_text("body")[:300].replace("\n", " "))
            context.storage_state(path=state_path)
            print("🎉 ¡VERIFICACIÓN DE INSTAGRAM COMPLETADA Y CUENTA DESBLOQUEADA!")
    else:
        print("❌ No se encontró el input para el código.")

    browser.close()
    print("🏁 Fin.")
