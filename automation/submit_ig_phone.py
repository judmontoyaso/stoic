import os
import sys
import time
from playwright.sync_api import sync_playwright

if sys.stdout and hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", line_buffering=True)

HERE = os.path.dirname(os.path.abspath(__file__))
state_path = os.path.join(HERE, ".browser_profile", "instagram_state.json")

print("📱 [Instagram Phone Verification] Ingresando número +57 3015386556...")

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

    # 1. Si está el botón Continue inicial
    continue_btn = page.locator("div[role='button']:has-text('Continue'), button:has-text('Continue')").first
    if continue_btn.count():
        print("Clic en Continue inicial...")
        continue_btn.click()
        time.sleep(3)

    # 2. Inspeccionar elementos en la pantalla de teléfono
    page.screenshot(path=os.path.join(HERE, "ig_phone_screen_before.png"))
    
    # Inspeccionar selectores de país y teléfono
    inputs = page.evaluate("""() => {
        return Array.from(document.querySelectorAll('input, select, [role="combobox"], [role="button"], button')).map(el => ({
            tag: el.tagName,
            type: el.getAttribute('type'),
            role: el.getAttribute('role'),
            text: el.innerText.trim(),
            placeholder: el.getAttribute('placeholder')
        }));
    }""")
    print("Elementos en pantalla:", inputs)

    # 3. Seleccionar país Colombia (+57)
    # Hacer clic en el selector de país (que dice "US +1")
    country_btn = page.locator("div[role='button']:has-text('+1'), div:has-text('US +1'), button:has-text('+1')").last
    if country_btn.count():
        print(f"Haciendo clic en selector de país: {country_btn.inner_text()}...")
        country_btn.click()
        time.sleep(2)
        page.screenshot(path=os.path.join(HERE, "ig_country_dropdown.png"))

        # Buscar Colombia en la lista o escribir 'Colombia'
        search_country = page.locator("input[placeholder*='Search'], input[type='text']").first
        if search_country.count():
            search_country.fill("Colombia")
            time.sleep(1)
        
        colombia_opt = page.locator("div[role='button']:has-text('Colombia'), div:has-text('Colombia (+57)'), div:has-text('+57')").first
        if colombia_opt.count():
            print(f"Seleccionando opción Colombia: {colombia_opt.inner_text()}...")
            colombia_opt.click()
            time.sleep(2)
        else:
            print("Buscando por texto Colombia directo...")
            page.locator("text='Colombia'").first.click()
            time.sleep(2)

    # 4. Rellenar el número de teléfono 3015386556
    phone_input = page.locator("input[placeholder*='Phone number'], input[type='tel'], input[type='text']").last
    if phone_input.count():
        print("Escribiendo número de teléfono 3015386556...")
        phone_input.fill("3015386556")
        time.sleep(1)

    page.screenshot(path=os.path.join(HERE, "ig_phone_filled.png"))

    # 5. Clic en Send code
    send_btn = page.locator("div[role='button']:has-text('Send code'), button:has-text('Send code')").first
    if send_btn.count():
        print("Haciendo clic en 'Send code'...")
        send_btn.click()
        time.sleep(6)
        page.screenshot(path=os.path.join(HERE, "ig_code_requested.png"))
        print("Texto en pantalla tras pedir código:", page.inner_text("body")[:300].replace("\n", " "))
        context.storage_state(path=state_path)

    browser.close()
    print("🏁 Proceso de envío de SMS completado.")
