import os
import sys
import time
from playwright.sync_api import sync_playwright

if sys.stdout and hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", line_buffering=True)

HERE = os.path.dirname(os.path.abspath(__file__))
state_path = os.path.join(HERE, ".browser_profile", "tiktok_state.json")
video_path = os.path.abspath(os.path.join(HERE, "output", "lote_10_videos", "dia_08", "stoicom_dia_08.mp4"))

print("Investigando qué pasa exactamente al hacer clic en Post en TikTok Studio...")

with sync_playwright() as p:
    browser = p.chromium.launch(
        headless=True,
        args=["--disable-blink-features=AutomationControlled"]
    )
    context = browser.new_context(
        storage_state=state_path,
        viewport={'width': 1280, 'height': 900},
        user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36"
    )
    page = context.new_page()
    page.add_init_script("Object.defineProperty(navigator, 'webdriver', {get: () => undefined})")

    url = "https://www.tiktok.com/tiktokstudio/upload"
    page.goto(url, wait_until="commit", timeout=40000)

    # Esperar file input
    file_input = None
    for i in range(25):
        time.sleep(2)
        fi = page.locator("input[type='file']").first
        if fi.count():
            file_input = fi
            break
        print(f"Esperando cargador... ({(i+1)*2}s)")

    if not file_input:
        print("No se encontró file input")
        browser.close()
        sys.exit(1)

    print("Subiendo video...")
    file_input.set_input_files(video_path)
    time.sleep(20)
    page.screenshot(path=os.path.join(HERE, "debug_tt_step1_uploaded.png"))

    # Rellenar caption
    print("Ingresando caption...")
    editor = page.locator(".public-DraftEditor-content, div[contenteditable='true']").first
    if editor.count():
        editor.click(force=True)
        time.sleep(1)
        page.keyboard.insert_text("Tu fisiología matutina define cómo te comunicas el resto del día. Domina tu cuerpo antes de responder al mundo. #Estoicismo #ComunicacionAsertiva #HabitosMatutinos #DesarrolloPersonal #ClaridadMental\n\n🏛 Día 8 de 90. Entrena tu comunicación gratis en stoicom.app")
        time.sleep(2)

    page.screenshot(path=os.path.join(HERE, "debug_tt_step2_caption.png"))

    # Scroll hacia abajo
    page.evaluate("window.scrollTo(0, document.body.scrollHeight)")
    time.sleep(2)

    # Localizar Post
    post_btn = page.locator("button:has-text('Post')").filter(has_not_text="schedule").last
    print(f"Botón Post texto: '{post_btn.inner_text()}', visible: {post_btn.is_visible()}, enabled: {post_btn.is_enabled()}")

    print("Haciendo clic en Post...")
    post_btn.click(force=True)
    time.sleep(3)
    page.screenshot(path=os.path.join(HERE, "debug_tt_step3_after_click.png"))

    # Ver si hay diálogo o captcha
    for sec in range(1, 8):
        time.sleep(2)
        # Check for captcha or modals
        captcha = page.locator(".captcha, .secsdk-captcha-drag-wrapper, [class*='captcha'], iframe[src*='captcha']")
        modal = page.locator("div[role='dialog'], .TUXModal")
        print(f"[{sec*2}s] URL: {page.url} | Modals: {modal.count()} | Captcha: {captcha.count()}")
        page.screenshot(path=os.path.join(HERE, f"debug_tt_step4_sec_{sec*2}.png"))

    browser.close()
    print("Investigación completada.")
