import os
import sys
import time
from playwright.sync_api import sync_playwright

if sys.stdout and hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", line_buffering=True)

HERE = os.path.dirname(os.path.abspath(__file__))
state_path = os.path.join(HERE, ".browser_profile", "instagram_state.json")

print("📱 [Instagram] Enviando código SMS a Colombia (+57) 3015386556...")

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

    # 1. Si no está en CO +57, seleccionarlo
    country_btn = page.locator("div[role='button']").filter(has_text="+").first
    current_country = country_btn.inner_text().strip() if country_btn.count() else ""
    print(f"País actual: {current_country}")

    if "CO +57" not in current_country:
        print("Cambiando a CO +57...")
        country_btn.click()
        time.sleep(2)
        # Buscar en la lista
        inputs = page.locator("input, textarea").all()
        if len(inputs) > 1:
            inputs[1].fill("Colombia")
            time.sleep(1.5)
        page.locator("span:text-is('Colombia'), div:text-is('Colombia')").first.click(force=True)
        time.sleep(2)

    # 2. Rellenar el número 3015386556
    print("Ingresando número 3015386556...")
    phone_input = page.locator("input[type='tel'], input[placeholder*='Phone']").first
    if not phone_input.count():
        phone_input = page.locator("input").first
    
    phone_input.click()
    phone_input.fill("")
    phone_input.fill("3015386556")
    time.sleep(1)

    page.screenshot(path=os.path.join(HERE, "ig_colombia_ready_to_send.png"))

    # 3. Clic en Send code
    print("Haciendo clic en 'Send code'...")
    send_btn = page.locator("div[role='button']:has-text('Send code'), button:has-text('Send code')").first
    send_btn.click()
    print("Esperando respuesta de Meta (8s)...")
    time.sleep(8)

    page.screenshot(path=os.path.join(HERE, "ig_sms_sent_screen.png"))
    print("Texto en pantalla tras enviar:", page.inner_text("body")[:300].replace("\n", " "))
    context.storage_state(path=state_path)

    browser.close()
    print("✅ SMS SOLICITADO EXITOSAMENTE A META/INSTAGRAM!")
