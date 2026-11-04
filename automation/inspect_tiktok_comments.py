import os
import sys
import time
from playwright.sync_api import sync_playwright

if sys.stdout and hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", line_buffering=True)

HERE = os.path.dirname(os.path.abspath(__file__))
state_path = os.path.join(HERE, ".browser_profile", "tiktok_state.json")

test_video_url = "https://www.tiktok.com/@modo.verbo/video/7686710407364480264"
print(f"🎬 [TikTok] Inspeccionando video: {test_video_url}...")

with sync_playwright() as p:
    browser = p.chromium.launch(
        headless=True,
        args=["--disable-blink-features=AutomationControlled"]
    )
    context = browser.new_context(
        storage_state=state_path,
        viewport={'width': 1280, 'height': 850},
        user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36"
    )
    page = context.new_page()
    page.add_init_script("Object.defineProperty(navigator, 'webdriver', {get: () => undefined})")

    page.goto(test_video_url, wait_until="domcontentloaded", timeout=30000)
    time.sleep(5)

    page.screenshot(path=os.path.join(HERE, "tiktok_video_inspect.png"))
    print("   Captura guardada en tiktok_video_inspect.png")

    # Identificar selectores de comentarios
    comment_box = page.locator("div[contenteditable='true'], div[data-e2e='comment-input'], textarea[placeholder*='comment'], div[placeholder*='Añadir comentario'], div[placeholder*='Add comment']").first
    print("   Selector de caja de comentarios encontrado:", comment_box.count())

    browser.close()
    print("✅ Inspección completada.")
