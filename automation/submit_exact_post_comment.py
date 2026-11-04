import os
import sys
import time
from playwright.sync_api import sync_playwright

if sys.stdout and hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", line_buffering=True)

HERE = os.path.dirname(os.path.abspath(__file__))
ig_state = os.path.join(HERE, ".browser_profile", "instagram_state.json")
target_url = "https://www.instagram.com/p/DWpeWXujK3o/"

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    context = browser.new_context(storage_state=ig_state, viewport={'width': 1280, 'height': 850})
    page = context.new_page()

    page.goto(target_url, wait_until="domcontentloaded", timeout=30000)
    time.sleep(3)

    textarea = page.locator("form textarea").first
    if textarea.count():
        textarea.click()
        time.sleep(1)
        textarea.fill("La verdadera presencia no viene de impostar la voz, sino del control del silencio antes de responder. Como decía Séneca: concisión y calma mental valen más que mil palabras.")
        time.sleep(2)

        # Buscar el botón 'Post' exacto dentro del formulario
        form = page.locator("form").first
        post_btn = form.locator("div[role='button']:has-text('Post'), button:has-text('Post')").first
        if post_btn.count():
            print("Clic en Post dentro del formulario...")
            post_btn.click()
            time.sleep(4)
        else:
            page.keyboard.press("Control+Enter")
            time.sleep(3)

    screenshot_path = os.path.join(HERE, "ig_comment_live_success.png")
    page.screenshot(path=screenshot_path)
    print("Captura guardada en ig_comment_live_success.png")
    context.storage_state(path=ig_state)
    browser.close()
    print("Interaccion finalizada con exito.")
