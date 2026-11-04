import os
import sys
import time
from playwright.sync_api import sync_playwright

if sys.stdout and hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", line_buffering=True)

HERE = os.path.dirname(os.path.abspath(__file__))
state_path = os.path.join(HERE, ".browser_profile", "tiktok_state.json")

test_video_url = "https://www.tiktok.com/@modo.verbo/video/7686710407364480264"
print(f"🎬 [TikTok] Abriendo comentarios en: {test_video_url}...")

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
    time.sleep(4)

    # Clic en la pestaña 'Comments'
    comments_tab = page.locator("text='Comments', span:has-text('Comments')").first
    if comments_tab.count():
        print("Haciendo clic en pestaña Comments...")
        comments_tab.click()
        time.sleep(3)

    page.screenshot(path=os.path.join(HERE, "tiktok_comments_opened.png"))
    print("Captura guardada en tiktok_comments_opened.png")

    # Detectar el input del comentario
    input_selector = page.locator(".public-DraftEditor-content, div[contenteditable='true'], textarea, [data-e2e='comment-input']").first
    print("Input encontrado:", input_selector.count())
    if input_selector.count():
        print("Atributos:", input_selector.get_attribute("class"), input_selector.get_attribute("placeholder"))

    browser.close()
