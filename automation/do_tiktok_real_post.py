import os
import sys
import time
from playwright.sync_api import sync_playwright

if sys.stdout and hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", line_buffering=True)

HERE = os.path.dirname(os.path.abspath(__file__))
state_path = os.path.join(HERE, ".browser_profile", "tiktok_state.json")
video_path = os.path.abspath(os.path.join(HERE, "output", "lote_10_videos", "dia_08", "stoicom_dia_08.mp4"))

print(f"Iniciando subida definitiva de Día 08 a TikTok...")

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
            print(f"Cargador listo tras {(i+1)*2}s.")
            break

    if not file_input:
        print("Error: No se encontró file input")
        browser.close()
        sys.exit(1)

    print("1. Subiendo video...")
    file_input.set_input_files(video_path)
    time.sleep(18)

    # Caption
    print("2. Escribiendo caption...")
    editor = page.locator(".public-DraftEditor-content, div[contenteditable='true']").first
    if editor.count():
        editor.click(force=True)
        time.sleep(1)
        caption = "Tu fisiología matutina define cómo te comunicas el resto del día. Domina tu cuerpo antes de responder al mundo. #Estoicismo #ComunicacionAsertiva #HabitosMatutinos #DesarrolloPersonal #ClaridadMental\n\n🏛 Día 8 de 90. Entrena tu comunicación gratis en stoicom.app"
        page.keyboard.insert_text(caption)
        time.sleep(2)

    page.evaluate("window.scrollTo(0, document.body.scrollHeight)")
    time.sleep(2)

    # 3. Primer clic en Post
    print("3. Haciendo clic inicial en Post...")
    post_btns = page.locator("button:has-text('Post')").filter(has_not_text="schedule")
    post_btns.last.click(force=True)
    time.sleep(3)

    # 4. Manejar modal "Turn on automatic content checks?"
    turn_on = page.locator("button:has-text('Turn on')")
    if turn_on.count() and turn_on.first.is_visible():
        print("4. Modal detectado. Haciendo clic en 'Turn on'...")
        turn_on.first.click(force=True)
        time.sleep(3)

    # 5. Clic en Post
    print("5. Haciendo clic en Post...")
    final_post = page.locator("button:has-text('Post')").filter(has_not_text="schedule").last
    final_post.click(force=True)
    time.sleep(3)

    # 6. Manejar modal "Continue to post? / Post now"
    post_now = page.locator("button:has-text('Post now')")
    if post_now.count() and post_now.first.is_visible():
        print("6. Detectado modal 'Continue to post?'. Haciendo clic en 'Post now'...")
        post_now.first.click(force=True)
        time.sleep(5)

    # 7. Esperar confirmación de subida o modal de éxito
    print("7. Esperando procesamiento de TikTok...")
    confirmed = False
    for s in range(30):
        time.sleep(2)
        # Verificar si aparece "Your video has been uploaded" o "Manage your posts"
        success_dialog = page.locator("text='Your video has been uploaded', text='Manage your posts', text='Tu video ha sido subido'")
        if success_dialog.count():
            print(f"🎉 ¡CONFIRMACIÓN DE SUBIDA DETECTADA tras {(s+1)*2}s!")
            confirmed = True
            break
        if "content" in page.url or "manage" in page.url:
            print(f"🎉 ¡REDIRECCIÓN A CONTENIDO CONFIRMADA tras {(s+1)*2}s!")
            confirmed = True
            break
        print(f"   Esperando confirmación... ({(s+1)*2}s)")

    page.screenshot(path=os.path.join(HERE, "tt_dia_08_final_proof.png"))
    context.storage_state(path=state_path)
    browser.close()
    if confirmed:
        print("✅ Día 08 publicado con éxito en TikTok!")
    else:
        print("⚠️ Proceso finalizado. Revisa tt_dia_08_final_proof.png")
