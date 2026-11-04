import os
import sys
import time
from playwright.sync_api import sync_playwright

if sys.stdout and hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", line_buffering=True)

if len(sys.argv) < 2:
    print("Uso: py upload_and_verify_tiktok.py <NUMERO_DIA>")
    sys.exit(1)

DAY = int(sys.argv[1])
HERE = os.path.dirname(os.path.abspath(__file__))
state_path = os.path.join(HERE, ".browser_profile", "tiktok_state.json")

# Determinar carpeta
if DAY <= 10:
    day_dir = os.path.join(HERE, "output", "lote_10_videos", f"dia_{DAY:02d}")
elif DAY <= 20:
    day_dir = os.path.join(HERE, "output", "lote_11_20", f"dia_{DAY:02d}")
elif DAY <= 30:
    day_dir = os.path.join(HERE, "output", "lote_21_30", f"dia_{DAY:02d}")
else:
    day_dir = os.path.join(HERE, "output", "lote_31_40", f"dia_{DAY:02d}")

video_path = os.path.abspath(os.path.join(day_dir, f"stoicom_dia_{DAY:02d}.mp4"))
caption_path = os.path.abspath(os.path.join(day_dir, "caption.txt"))

with open(caption_path, "r", encoding="utf-8") as f:
    caption_text = f.read().strip()
if "stoicom.app" not in caption_text:
    caption_text += f"\n\n🏛 Día {DAY} de 90. Entrena tu comunicación gratis en stoicom.app"

print(f"🚀 [TikTok Uploader Pro] Publicando DÍA {DAY}...")
print(f"📁 Video: {video_path}")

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
    page.goto(upload_url, wait_until="commit", timeout=45000)

    # 1. Esperar file input
    file_input = None
    for i in range(40):
        time.sleep(2)
        fi = page.locator("input[type='file']").first
        if fi.count():
            file_input = fi
            print(f"   Input de archivo listo tras {(i+1)*2}s.")
            break
        for f in page.frames:
            fi = f.locator("input[type='file']").first
            if fi.count():
                file_input = fi
                print(f"   Input de archivo encontrado en iframe tras {(i+1)*2}s.")
                break
        if file_input:
            break

    if not file_input:
        print("❌ Error: No se encontró selector de archivo.")
        page.screenshot(path=os.path.join(HERE, f"tt_err_input_dia_{DAY}.png"))
        browser.close()
        sys.exit(1)

    # 2. Adjuntar video
    print("2. Adjuntando archivo de video...")
    file_input.set_input_files(video_path)

    # 3. Esperar que el video termine de subirse (100% o estado 'Uploaded')
    print("3. Esperando subida completa del video al servidor de TikTok...")
    upload_done = False
    for i in range(60): # Hasta 120 segundos
        time.sleep(2)
        page_text = page.locator("body").inner_text()
        if "Uploaded" in page_text or "100%" in page_text:
            print(f"   Video subido al 100% tras {(i+1)*2}s.")
            upload_done = True
            break
        # También chequear si el progreso ya no aparece
        if i > 10 and "0B/" not in page_text and "%" not in page_text:
            print(f"   Progreso completado tras {(i+1)*2}s.")
            upload_done = True
            break
        if (i+1) % 5 == 0:
            print(f"   Subiendo video... ({(i+1)*2}s)")

    time.sleep(3)

    # Descartar modales iniciales si los hay
    page.keyboard.press("Escape")
    time.sleep(1)

    # 4. Rellenar caption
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
        print("   ⚠️ No se encontró editor de caption.")

    # Scroll hacia abajo para ver el botón Post
    page.evaluate("window.scrollTo(0, document.body.scrollHeight)")
    time.sleep(2)

    # 5. Localizar y esperar que el botón Post esté habilitado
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
        print(f"   Esperando que el botón Post se habilite... ({attempt+1})")
        time.sleep(2)

    if not post_btn:
        print("❌ No se encontró el botón Post habilitado.")
        page.screenshot(path=os.path.join(HERE, f"tt_err_postbtn_dia_{DAY}.png"))
        browser.close()
        sys.exit(1)

    # 6. Hacer clic en Post
    print("6. Haciendo clic en Post...")
    post_btn.scroll_into_view_if_needed()
    post_btn.click()
    time.sleep(3)

    # Si aparece el modal "Turn on content checks"
    dialog = page.locator("div[role='dialog'], .TUXModal, .modal-container")
    if dialog.count() and dialog.first.is_visible():
        print("   Detectado modal de verificación. Haciendo clic en Turn on...")
        turn_on = dialog.locator("button:has-text('Turn on'), button:has-text('Cancel')").first
        if turn_on.count():
            turn_on.click()
            time.sleep(3)

    # Si aparece "Continue to post? -> Post now"
    post_now = page.locator("button:has-text('Post now')").first
    if post_now.count() and post_now.is_visible():
        print("   Detectado modal 'Post now'. Clic en Post now...")
        post_now.click()
        time.sleep(3)

    # 7. Esperar confirmación de publicación
    print("7. Esperando confirmación de TikTok...")
    confirmed = False
    for i in range(25): # 50 segundos
        time.sleep(2)
        body = page.locator("body").inner_text()
        if any(w in body for w in ["Your video has been uploaded", "Manage your posts", "Manage your video", "View profile", "Tu video se ha subido"]):
            print(f"🎉 ¡CONFIRMACIÓN RECIBIDA: Video subido exitosamente a TikTok tras {(i+1)*2}s!")
            confirmed = True
            break
        if "tiktokstudio/content" in page.url:
            print(f"🎉 Redirigido a lista de contenido tras {(i+1)*2}s!")
            confirmed = True
            break

    page.screenshot(path=os.path.join(HERE, f"tt_confirmed_dia_{DAY}.png"))
    context.storage_state(path=state_path)
    browser.close()

    if confirmed:
        print(f"✅ DÍA {DAY} PUBLICADO CON ÉXITO Y CONFIRMADO EN TIKTOK.")
    else:
        print(f"⚠️ Revisa captura en {os.path.join(HERE, f'tt_confirmed_dia_{DAY}.png')}")
