import os
import sys
import time
from playwright.sync_api import sync_playwright

if sys.stdout and hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", line_buffering=True)

HERE = os.path.dirname(os.path.abspath(__file__))
state_path = os.path.join(HERE, ".browser_profile", "tiktok_state.json")

print("💬 [TikTok Studio] Probando acceso a comentarios desde Creator Studio...")

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True, args=["--disable-blink-features=AutomationControlled"])
    context = browser.new_context(
        storage_state=state_path,
        viewport={'width': 1280, 'height': 850},
        user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36"
    )
    page = context.new_page()
    page.goto("https://www.tiktok.com/creator-center/content", wait_until="domcontentloaded", timeout=30000)
    time.sleep(4)

    # Buscar el icono de comentarios en la primera fila (video Día 3 o Día 2)
    # En audit_tiktok_creator.png, en la columna Actions hay: lápiz, ojo/abrir, burbuja de comentario, tres puntos
    comment_icons = page.locator("svg[class*='comment'], button:has-text('Comment'), [aria-label*='comment']").all()
    print("Iconos de comentario encontrados:", len(comment_icons))

    # Clic en la pestaña lateral de 'Comments' o 'Comentarios' en el menú izquierdo de Creator Center
    # En el menú izquierdo de Creator Studio hay iconos: Dashboard, Content, Analytics, Comments...
    # El 4to icono del menú izquierdo es una burbuja con líneas de texto (Comments)
    side_comment_btn = page.locator("a[href*='comment'], div[data-menu-id*='comment']").first
    print("Botón lateral de comentarios:", side_comment_btn.count())

    browser.close()
