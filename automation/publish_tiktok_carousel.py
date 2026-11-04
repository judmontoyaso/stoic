import os
import sys
import glob
import time
from playwright.sync_api import sync_playwright

if sys.stdout and hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", line_buffering=True)

HERE = os.path.dirname(os.path.abspath(__file__))
PROFILE_DIR = os.path.join(HERE, ".browser_profile")
state_path = os.path.join(PROFILE_DIR, "tiktok_state.json")

folder_name = sys.argv[1] if len(sys.argv) > 1 else "dia_01"
folder_path = os.path.join(HERE, "output", "carruseles", folder_name)

if not os.path.exists(folder_path):
    print(f"❌ Carpeta no encontrada: {folder_path}")
    sys.exit(1)

images = sorted(glob.glob(os.path.join(folder_path, "*.jpg")))
if not images:
    print(f"❌ No se encontraron imágenes en {folder_path}")
    sys.exit(1)

caption_file = os.path.join(folder_path, "caption.txt")
caption_text = ""
if os.path.exists(caption_file):
    with open(caption_file, "r", encoding="utf-8") as f:
        caption_text = f.read().strip()

# Asegurar hashtags y mención de stoicom.app si no están
if "stoicom.app" not in caption_text.lower():
    caption_text += "\n\nEntrena tu comunicación en stoicom.app"

print(f"⚫ [TikTok Carousel] Iniciando publicación de carrusel '{folder_name}'...")
print(f"🖼️ {len(images)} imágenes listas:")
for img in images:
    print(f"   - {os.path.basename(img)}")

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
    print(f"0. Cargando {upload_url}...")
    try:
        page.goto(upload_url, wait_until="commit", timeout=45000)
    except Exception as e:
        print(f"   Aviso en carga: {e}")

    # Esperar interfaz
    print("   Esperando interfaz de TikTok Studio...")
    photos_tab = page.get_by_text("Photos", exact=True)
    for i in range(25):
        time.sleep(2)
        if photos_tab.count() and photos_tab.first.is_visible():
            print(f"   Pestaña Photos visible tras {(i+1)*2}s.")
            break

    # Clic en Photos
    print("1. Cambiando a pestaña 'Photos'...")
    if photos_tab.count():
        photos_tab.first.click(force=True)
        time.sleep(3)
    else:
        print("⚠️ No se encontró pestaña Photos directa, buscando botones...")
        alt_tab = page.locator("div[role='tab']:has-text('Photos'), button:has-text('Photos')").first
        if alt_tab.count():
            alt_tab.click(force=True)
            time.sleep(3)

    page.screenshot(path=os.path.join(HERE, "tt_photos_tab.png"))

    # Localizar input file
    print("2. Localizando input de archivos...")
    file_input = None
    for i in range(15):
        fi = page.locator("input[type='file']").first
        if fi.count():
            file_input = fi
            print(f"   Input file encontrado tras {(i+1)*2}s.")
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
        print("❌ No se encontró input[type='file'].")
        page.screenshot(path=os.path.join(HERE, "tt_carousel_err_input.png"))
        browser.close()
        sys.exit(1)

    print(f"3. Subiendo {len(images)} imágenes en lote...")
    file_input.set_input_files(images)
    print("   Esperando procesamiento de fotos (20s)...")
    time.sleep(20)
    page.screenshot(path=os.path.join(HERE, "tt_carousel_uploaded.png"))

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
        print("   Caption ingresado.")
    else:
        print("⚠️ Editor de caption no encontrado directamente.")

    # Scroll hacia abajo
    page.evaluate("window.scrollTo(0, document.body.scrollHeight)")
    time.sleep(2)

    # Localizar botón Post
    print("5. Localizando botón Post...")
    post_btn = None
    for attempt in range(15):
        candidates = page.locator("button:has-text('Post'), button:has-text('Publicar')").filter(has_not_text="schedule").all()
        for b in reversed(candidates):
            if b.is_visible():
                post_btn = b
                break
        if post_btn and post_btn.is_enabled():
            print("   Botón Post encontrado y habilitado!")
            break
        print(f"   Esperando habilitación del botón Post... ({attempt+1})")
        time.sleep(2)

    if not post_btn:
        print("❌ Botón Post no disponible.")
        page.screenshot(path=os.path.join(HERE, "tt_carousel_err_postbtn.png"))
        browser.close()
        sys.exit(1)

    # Click Post
    print("6. Haciendo clic en Post...")
    post_btn.scroll_into_view_if_needed()
    post_btn.click(force=True)
    time.sleep(3)

    # Si aparece modal de checks
    dialog = page.locator("div[role='dialog'], .TUXModal, .modal-container")
    if dialog.count() and dialog.first.is_visible():
        print("   Detectado modal de verificación. Descartando/Turn on...")
        turn_on = dialog.locator("button:has-text('Turn on'), button:has-text('Cancel')").first
        if turn_on.count():
            turn_on.click(force=True)
            time.sleep(3)

    final_post = page.locator("button:has-text('Post'), button:has-text('Publicar')").filter(has_not_text="schedule").last
    if final_post.count() and final_post.is_visible():
        print("   Re-confirmando Post si quedó botón...")
        final_post.click(force=True)
        time.sleep(3)

    post_now = page.locator("button:has-text('Post now')").first
    if post_now.count() and post_now.is_visible():
        print("   Detectado modal 'Post now'. Clic en Post now...")
        post_now.click(force=True)
        time.sleep(3)

    print("7. Esperando confirmación de publicación (35s)...")
    confirmed = False
    for i in range(18):
        time.sleep(2)
        body = page.locator("body").inner_text()
        if any(w in body for w in ["Your video has been uploaded", "Your photo has been uploaded", "Manage your posts", "Manage your video", "View profile", "Tu video se ha subido", "Tu foto se ha subido"]):
            print(f"🎉 ¡CONFIRMACIÓN RECIBIDA tras {(i+1)*2}s!")
            confirmed = True
            break
        if "tiktokstudio/content" in page.url:
            print(f"🎉 Redirigido a lista de contenido tras {(i+1)*2}s!")
            confirmed = True
            break

    page.screenshot(path=os.path.join(HERE, "tt_carousel_published.png"))
    context.storage_state(path=state_path)
    browser.close()

    if confirmed:
        print(f"✅ CARRUSEL '{folder_name}' PUBLICADO CON ÉXITO EN TIKTOK.")
    else:
        print("⚠️ Publicación enviada, revisa la captura tt_carousel_published.png")
