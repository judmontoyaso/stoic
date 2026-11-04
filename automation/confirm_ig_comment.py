import os
import sys
import time
from playwright.sync_api import sync_playwright

HERE = os.path.dirname(os.path.abspath(__file__))
ig_state = os.path.join(HERE, ".browser_profile", "instagram_state.json")
target_url = "https://www.instagram.com/p/DWpeWXujK3o/"

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    context = browser.new_context(storage_state=ig_state, viewport={'width': 1280, 'height': 850})
    page = context.new_page()

    print(f"Abriendo {target_url}...")
    page.goto(target_url, wait_until="domcontentloaded", timeout=30000)
    time.sleep(3)

    textarea = page.locator("form textarea").first
    if textarea.count():
        print("Escribiendo comentario...")
        textarea.click()
        time.sleep(1)
        textarea.fill("La verdadera presencia no viene de impostar la voz, sino del control del silencio antes de responder. Como decía Séneca: concisión y calma mental valen más que mil palabras.")
        time.sleep(1)

        # En Instagram web, el botón Post es clickeable cuando hay texto
        post_btns = page.locator("div[role='button']:has-text('Post'), div[role='button']:has-text('Publicar')").all()
        for btn in post_btns:
            try:
                if btn.is_visible():
                    print("Haciendo clic en:", btn.inner_text())
                    btn.click()
                    time.sleep(2)
                    break
            except Exception:
                pass

        page.keyboard.press("Enter")
        time.sleep(3)

    screenshot_path = os.path.join(HERE, "ig_comment_confirmed_live.png")
    page.screenshot(path=screenshot_path)
    print("Captura guardada en ig_comment_confirmed_live.png")
    context.storage_state(path=ig_state)
    browser.close()
    print("✅ Finalizado.")
