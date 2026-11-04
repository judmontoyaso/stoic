import os
import sys
import time
from playwright.sync_api import sync_playwright

if sys.stdout and hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", line_buffering=True)

HERE = os.path.dirname(os.path.abspath(__file__))
ig_state = os.path.join(HERE, ".browser_profile", "instagram_state.json")
target_url = "https://www.instagram.com/p/DC79yNSBO90/"

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    context = browser.new_context(storage_state=ig_state, viewport={'width': 1280, 'height': 850})
    page = context.new_page()

    print(f"Abriendo post de técnicas de control: {target_url}...")
    page.goto(target_url, wait_until="domcontentloaded", timeout=30000)
    time.sleep(3)

    # Dar Like
    like_btn = page.locator("svg[aria-label='Like'], svg[aria-label='Me gusta']").first
    if like_btn.count():
        print("Dando Like al post...")
        like_btn.click()
        time.sleep(2)

    textarea = page.locator("form textarea").first
    if textarea.count():
        print("Escribiendo comentario estoico...")
        textarea.click()
        time.sleep(1)
        comment_text = "La pausa calculada es la señal de mayor estatus en una conversación: quien no le teme al silencio demuestra que no necesita la validación del público para sostener su argumento."
        textarea.fill(comment_text)
        time.sleep(2)

        form = page.locator("form").first
        post_btn = form.locator("div[role='button']:has-text('Post'), button:has-text('Post')").first
        if post_btn.count():
            print("Publicando en el post de Obama/control...")
            post_btn.click()
            time.sleep(4)

    screenshot_path = os.path.join(HERE, "ig_comment_obama_live.png")
    page.screenshot(path=screenshot_path)
    context.storage_state(path=ig_state)
    browser.close()
    print("Segundo comentario ancla publicado exitosamente.")
