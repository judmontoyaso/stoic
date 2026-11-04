import os
import sys
import time
from playwright.sync_api import sync_playwright

if sys.stdout and hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", line_buffering=True)

HERE = os.path.dirname(os.path.abspath(__file__))
ig_state = os.path.join(HERE, ".browser_profile", "instagram_state.json")

# Post seleccionado del grid de #oratoria: "Clase de oratoria BAJO PRESIÓN" o técnicas de control
target_post_url = "https://www.instagram.com/p/DWpeWXujK3o/"

print(f"🎬 [Instagram Growth] Analizando publicación e interactuando en: {target_post_url}")

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    context = browser.new_context(storage_state=ig_state, viewport={'width': 1280, 'height': 850})
    page = context.new_page()

    page.goto(target_post_url, wait_until="domcontentloaded", timeout=30000)
    time.sleep(4)

    page.screenshot(path=os.path.join(HERE, "ig_post_view.png"))
    print("Captura inicial guardada en ig_post_view.png")

    # 1. Dar Like al post (botón con svg aria-label="Like" o "Me gusta")
    like_btn = page.locator("svg[aria-label='Like'], svg[aria-label='Me gusta']").first
    if like_btn.count():
        print("Dando Like a la publicación...")
        like_btn.click()
        time.sleep(2)

    # 2. Localizar el campo de comentario
    comment_area = page.locator("textarea[aria-label*='Add a comment'], textarea[aria-label*='Añade un comentario'], form textarea").first
    if comment_area.count():
        print("Campo de comentario detectado. Escribiendo reflexión estoica de alto valor...")
        comment_area.click()
        time.sleep(1)

        valuable_comment = "La verdadera presencia al hablar no viene de impostar la voz ni de gestos exagerados, sino del control del silencio antes de responder. Como decía Séneca: concisión y calma mental valen más que mil palabras adornadas."
        comment_area.fill(valuable_comment)
        time.sleep(2)

        # Buscar botón Post / Publicar
        post_btn = page.locator("div[role='button']:has-text('Post'), div[role='button']:has-text('Publicar')").first
        if post_btn.count():
            print("Publicando comentario ancla...")
            post_btn.click()
            time.sleep(3)
            print("✅ Comentario publicado con éxito.")
        else:
            page.keyboard.press("Enter")
            time.sleep(3)

    page.screenshot(path=os.path.join(HERE, "ig_comment_result.png"))
    context.storage_state(path=ig_state)
    browser.close()

print("🏁 Interacción completada.")
