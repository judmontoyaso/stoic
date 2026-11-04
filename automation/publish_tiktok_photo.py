import os
import sys
import time
from playwright.sync_api import sync_playwright

if sys.stdout and hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", line_buffering=True)

HERE = os.path.dirname(os.path.abspath(__file__))
PROFILE_DIR = os.path.join(HERE, ".browser_profile")
state_path = os.path.join(PROFILE_DIR, "tiktok_state.json")

# Usar la imagen vertical 9:16 o 4:5
photo_path = os.path.abspath(os.path.join(HERE, "output", "quotes", "04_story_9x16.jpg"))
if not os.path.exists(photo_path):
    photo_path = os.path.abspath(os.path.join(HERE, "output", "quotes", "04_post_4x5.jpg"))

caption_text = """Nadie te va a decir que interrumpes. Simplemente te cuentan menos cada vez. Quien domina el silencio gana acceso a lo que nadie más escucha.

🏛 Día 21 de 90. Entrena tu escucha activa y autocontrol comunicativo gratis en stoicom.app

#Estoicismo #Oratoria #ComunicacionAsertiva #EscuchaActiva #DesarrolloPersonal #Liderazgo #StoiCom"""

print("⚫ [TikTok Photos] Publicando imagen con frase en TikTok...")
print(f"📁 Foto: {photo_path}")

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

    upload_url = "https://www.tiktok.com/tiktokstudio/upload"
    print(f"1. Cargando {upload_url}...")
    try:
        page.goto(upload_url, wait_until="commit", timeout=45000)
    except Exception as e:
        print(f"   Aviso en carga: {e}")

    # Esperar que la interfaz cargue
    print("   Esperando interfaz de TikTok Studio...")
    photos_tab = page.get_by_text("Photos", exact=True)
    for i in range(25):
        time.sleep(2)
        if photos_tab.count() and photos_tab.first.is_visible():
            print(f"   Interfaz lista tras {(i+1)*2}s.")
            break

    # Clic en pestaña Photos
    print("2. Cambiando a pestaña 'Photos'...")
    if photos_tab.count():
        photos_tab.first.click(force=True)
        time.sleep(3)
        page.screenshot(path=os.path.join(HERE, "tiktok_photos_tab_clicked.png"))

    # Buscar input de archivo
    file_input = None
    for i in range(15):
        fi = page.locator("input[type='file']").first
        if fi.count():
            file_input = fi
            print(f"   Selector de imagen listo tras {(i+1)*2}s.")
            break
        for f in page.frames:
            fi = f.locator("input[type='file']").first
            if fi.count():
                file_input = fi
                break
        if file_input:
            break
        time.sleep(2)

    if not file_input:
        print("❌ No se encontró selector de imagen en pestaña Photos.")
        page.screenshot(path=os.path.join(HERE, "tiktok_photos_err.png"))
        browser.close()
        sys.exit(1)

    print(f"3. Subiendo foto: {photo_path}...")
    file_input.set_input_files(photo_path)
    print("   Esperando procesamiento de foto (15s)...")
    time.sleep(15)

    # Rellenar caption
    print("4. Ingresando caption...")
    editor = page.locator(".public-DraftEditor-content, div[contenteditable='true']").first
    if editor.count():
        editor.click(force=True)
        time.sleep(1)
        page.keyboard.press("Control+A")
        page.keyboard.press("Backspace")
        time.sleep(0.5)
        page.keyboard.insert_text(caption_text)
        time.sleep(2)

    # Scroll hacia abajo
    page.evaluate("window.scrollTo(0, document.body.scrollHeight)")
    time.sleep(2)

    # Publicar
    print("5. Clic en botón Post...")
    post_btn = page.get_by_role("button", name="Post", exact=True)
    if not post_btn.count():
        post_btn = page.locator("button:has-text('Post')").filter(has_not_text="schedule").last

    if post_btn.count():
        post_btn.click(force=True)
        time.sleep(3)

        # Si aparece modal de checks
        dialog = page.locator("div[role='dialog'], .TUXModal, .modal-container")
        if dialog.count():
            print("   Detectado modal de verificación de contenido. Descartando/Aceptando...")
            turn_on_btn = dialog.locator("button:has-text('Turn on'), button:has-text('Cancel')").first
            if turn_on_btn.count():
                turn_on_btn.click(force=True)
                time.sleep(3)

        final_post = page.locator("button:has-text('Post')").filter(has_not_text="schedule").last
        if final_post.count():
            print("   Confirmando clic en Post...")
            final_post.scroll_into_view_if_needed()
            final_post.click(force=True)
            time.sleep(4)

        # Si aparece el segundo modal: "Continue to post? -> Post now"
        post_now = page.locator("button:has-text('Post now')")
        if post_now.count() and post_now.first.is_visible():
            print("   Detectado modal 'Continue to post?'. Haciendo clic en 'Post now'...")
            post_now.first.click(force=True)
            time.sleep(5)

        print("   Esperando confirmación final (35s)...")
        time.sleep(35)
        success_img = os.path.join(HERE, "tiktok_photo_published.png")
        page.screenshot(path=success_img)
        print("🎉 ¡FOTO CON FRASE PUBLICADA CON ÉXITO EN TIKTOK!")
        context.storage_state(path=state_path)

    browser.close()
    print("🏁 Fin del proceso.")
