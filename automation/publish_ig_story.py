import os
import sys
import time
from playwright.sync_api import sync_playwright

if sys.stdout and hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", line_buffering=True)

HERE = os.path.dirname(os.path.abspath(__file__))
state_path = os.path.join(HERE, ".browser_profile", "instagram_state.json")
if len(sys.argv) > 1 and os.path.exists(sys.argv[1]):
    story_img = os.path.abspath(sys.argv[1])
else:
    story_img = os.path.abspath(os.path.join(HERE, "output", "cine", "dia_31", "story_9x16.jpg"))

print(f"Subiendo historia: {story_img}")

with sync_playwright() as p:
    browser = p.chromium.launch(
        headless=True,
        args=["--disable-blink-features=AutomationControlled"]
    )
    device = p.devices['iPhone 14']
    context = browser.new_context(
        **device,
        storage_state=state_path
    )
    page = context.new_page()
    page.goto("https://www.instagram.com/", wait_until="commit", timeout=40000)
    
    print("Esperando que cargue Instagram mobile...")
    for i in range(25):
        time.sleep(2)
        for modal_text in ['Save', 'Save info', 'Save Info', 'Not now', 'Not Now', 'Ahora no', 'Guardar', 'Cancel', 'Cancelar']:
            m = page.locator(f"button:has-text('{modal_text}'), div[role='button']:has-text('{modal_text}')").first
            if m.is_visible():
                print(f"   Descartando modal mobile: {modal_text}")
                m.click()
                time.sleep(2)
                break
        if page.locator("div[role='button']:has-text('Your story'), div[role='button']:has-text('Tu historia'), svg[aria-label='Home']").count():
            print(f"Interfaz mobile lista tras {(i+1)*2}s.")
            break
    
    time.sleep(3)
    page.screenshot(path=os.path.join(HERE, "story_step0_home.png"))
    
    # Buscar el input de archivo correspondiente a la historia
    # En mobile web, suele haber un input para historias en la barra superior o en 'Your story'
    file_inputs = page.locator("input[type='file']")
    print(f"Total file inputs encontrados: {file_inputs.count()}")
    
    # Probar con el primer input de archivo (suele ser la cámara/historia en el header)
    story_input = file_inputs.first
    print("Adjuntando imagen al file input...")
    story_input.set_input_files(story_img)
    time.sleep(5)
    
    page.screenshot(path=os.path.join(HERE, "story_step1_preview.png"))
    
    # Buscar botones de publicación en el editor de historias
    print("\nBuscando botones de confirmación de historia:")
    buttons = page.locator("button, div[role='button']")
    for i in range(min(buttons.count(), 20)):
        txt = buttons.nth(i).inner_text().strip()
        if txt:
            print(f" - Boton: '{txt}'")
            
    # Si encontramos "Add to your story" o similar
    add_btn = page.locator("button:has-text('Add to your story'), button:has-text('Tu historia'), div[role='button']:has-text('Add to your story'), div[role='button']:has-text('Tu historia'), button:has-text('Share'), div[role='button']:has-text('Share')").first
    if add_btn.count():
        print(f"Haciendo clic en: {add_btn.inner_text()}")
        add_btn.click()
        time.sleep(10)
        page.screenshot(path=os.path.join(HERE, "story_step2_shared.png"))
        print("🎉 Historia procesada!")
    else:
        print("No se encontró botón directo de 'Add to your story'")

    context.storage_state(path=state_path)
    browser.close()
    print("Fin test historia.")
