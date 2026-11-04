import os
import sys
import time
from playwright.sync_api import sync_playwright

if sys.stdout and hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", line_buffering=True)

HERE = os.path.dirname(os.path.abspath(__file__))
state_path = os.path.join(HERE, ".browser_profile", "instagram_state.json")

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    context = browser.new_context(
        storage_state=state_path,
        viewport={'width': 1280, 'height': 850},
        user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36"
    )
    page = context.new_page()
    print("Abriendo Instagram...")
    page.goto('https://www.instagram.com/', wait_until='networkidle')
    time.sleep(3)

    # Check for Continue button (it is a div[role='button'])
    btn = page.locator("div[role='button']:has-text('Continue'), span:has-text('Continue'), div[role='button']:has-text('Continuar'), span:has-text('Continuar')").first
    if btn.is_visible():
        print("Encontrado botón Continuar, haciendo clic...")
        btn.click()
        time.sleep(8)

    # Check for Not now / Save info modals
    for text in ['Save info', 'Save Info', 'Not Now', 'Not now', 'Ahora no', 'Guardar información']:
        m = page.locator(f"button:has-text('{text}')").first
        if m.is_visible():
            print(f"Haciendo clic en modal: {text}")
            m.click()
            time.sleep(2)

    page.screenshot(path=os.path.join(HERE, "ig_after_continue.png"))
    print("URL actual:", page.url)

    create_btn = page.locator("svg[aria-label='New post'], svg[aria-label='Nuevo post']").first
    print("¿Botón Crear visible?:", create_btn.is_visible())

    context.storage_state(path=state_path)
    browser.close()
    print("Estado actualizado!")
