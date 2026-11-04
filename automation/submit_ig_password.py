import os
import sys
import time
from playwright.sync_api import sync_playwright

if sys.stdout and hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", line_buffering=True)

HERE = os.path.dirname(os.path.abspath(__file__))
state_path = os.path.join(HERE, os.getenv("IG_PASSWORD", ""), "instagram_state.json")

password = sys.argv[1] if len(sys.argv) > 1 else ".Jd0521ms."

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    context = browser.new_context(
        storage_state=state_path,
        viewport={'width': 1280, 'height': 850},
        user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36"
    )
    page = context.new_page()
    print("1. Abriendo Instagram...")
    page.goto('https://www.instagram.com/', wait_until='networkidle')
    time.sleep(3)

    # Si aparece el botón Continuar
    btn = page.locator("div[role='button']:has-text('Continue'), span:has-text('Continue'), div[role='button']:has-text('Continuar'), span:has-text('Continuar')").first
    if btn.is_visible():
        print("2. Clic en Continue...")
        btn.click()
        time.sleep(4)

    # Ahora buscar el input de contraseña en el modal
    pass_input = page.locator("input[type='password']").first
    if pass_input.is_visible():
        print("3. Ingresando contraseña...")
        pass_input.fill(password)
        time.sleep(1)
        login_btn = page.locator("div[role='button']:has-text('Log in'), button:has-text('Log in'), div[role='button']:has-text('Iniciar sesión'), button:has-text('Iniciar sesión')").first
        if login_btn.is_visible():
            print("4. Clic en Log in...")
            login_btn.click()
            time.sleep(8)

    # Check for modals: Save info / Not now
    for text in ['Save info', 'Save Info', 'Not Now', 'Not now', 'Ahora no', 'Guardar información', 'Cancel', 'Cancelar']:
        m = page.locator(f"button:has-text('{text}'), div[role='button']:has-text('{text}')").first
        if m.is_visible():
            print(f"Haciendo clic en modal: {text}")
            m.click()
            time.sleep(2)

    page.screenshot(path=os.path.join(HERE, "ig_after_pwd_submit.png"))
    print("URL actual tras password:", page.url)

    create_btn = page.locator("svg[aria-label='New post'], svg[aria-label='Nuevo post']").first
    print("¿Botón Crear visible?:", create_btn.is_visible())

    context.storage_state(path=state_path)
    browser.close()
    print("Finalizado intento de login con contraseña.")
