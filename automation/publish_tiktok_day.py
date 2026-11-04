import os
import sys
import time
from playwright.sync_api import sync_playwright

if sys.stdout and hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", line_buffering=True)

if len(sys.argv) < 2:
    print("❌ Uso: py publish_tiktok_day.py <NUMERO_DIA> [--cine]")
    sys.exit(1)

DAY = int(sys.argv[1])
USE_CINE = "--cine" in sys.argv

HERE = os.path.dirname(os.path.abspath(__file__))
PROFILE_DIR = os.path.join(HERE, ".browser_profile")
state_path = os.path.join(PROFILE_DIR, "tiktok_state.json")

# Determinar carpeta (prioriza cine si se pide o si existe)
cine_dir = os.path.join(HERE, "output", "cine", f"dia_{DAY:02d}")
if USE_CINE or os.path.exists(os.path.join(cine_dir, f"stoicom_dia_{DAY:02d}.mp4")):
    day_dir = cine_dir
elif DAY <= 10:
    day_dir = os.path.join(HERE, "output", "lote_10_videos", f"dia_{DAY:02d}")
elif DAY <= 20:
    day_dir = os.path.join(HERE, "output", "lote_11_20", f"dia_{DAY:02d}")
elif DAY <= 30:
    day_dir = os.path.join(HERE, "output", "lote_21_30", f"dia_{DAY:02d}")
else:
    day_dir = os.path.join(HERE, "output", "lote_31_40", f"dia_{DAY:02d}")

video_path = os.path.abspath(os.path.join(day_dir, f"stoicom_dia_{DAY:02d}.mp4"))
caption_path = os.path.abspath(os.path.join(day_dir, "caption.txt"))

if not os.path.exists(video_path):
    print(f"❌ Error: No existe el video en {video_path}")
    sys.exit(1)

with open(caption_path, "r", encoding="utf-8") as f:
    caption_text = f.read().strip()

# Asegurar llamado a la acción claro
if "stoicom.app" not in caption_text:
    caption_text += f"\n\n🏛 Día {DAY} de 90. Entrena tu comunicación gratis en stoicom.app"

print(f"⚫ [TikTok Publisher] Publicando DÍA {DAY}...")
print(f"📁 Video: {video_path}")
print(f"📝 Caption:\n{caption_text}\n")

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

    file_input = None
    for i in range(45):
        time.sleep(2)
        fi = page.locator("input[type='file']").first
        if fi.count():
            file_input = fi
            print(f"   Input de archivo listo después de {(i+1)*2}s.")
            break
        for f in page.frames:
            fi = f.locator("input[type='file']").first
            if fi.count():
                file_input = fi
                print(f"   Input de archivo encontrado en iframe después de {(i+1)*2}s.")
                break
        if file_input:
            break
        print(f"   Esperando cargador de TikTok... ({(i+1)*2}s)")

    if not file_input:
        page.screenshot(path=os.path.join(HERE, "tt_upload_timeout.png"))
        print("❌ No se encontró selector de archivo.")
        browser.close()
        sys.exit(1)

    # 2. Adjuntar video
    print("2. Adjuntando archivo de video...")
    file_input.set_input_files(video_path)

    # 3. Esperar que el video termine de subirse (100% o 'Uploaded')
    print("3. Esperando subida completa del video al servidor de TikTok...")
    for i in range(120): # Hasta 240s
        time.sleep(2)
        page_text = page.locator("body").inner_text()
        if "Uploaded" in page_text or "100%" in page_text:
            print(f"   Video subido al 100% tras {(i+1)*2}s.")
            time.sleep(6)
            break
        if (i+1) % 10 == 0:
            print(f"   Subiendo video... ({(i+1)*2}s)")

    time.sleep(5)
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
        print("   Caption ingresado con éxito.")

    # 5. Bucle de clic en Post y resolución de modales
    print("5. Publicando video (resolviendo modales y confirmación)...")
    success = False
    for step in range(30): # Hasta 150s
        # Verificar si ya se publicó o si hay modal de éxito
        body_text = page.locator("body").inner_text()
        if any(w in body_text for w in ["Your video has been uploaded", "Manage your posts", "Manage your video", "View profile", "Tu video se ha subido"]):
            print(f"🎉 ¡CONFIRMACIÓN ENCONTRADA EN PÁGINA (Paso {step})!")
            success = True
            break
        if "tiktokstudio/content" in page.url:
            print(f"🎉 ¡Redirigido a lista de contenido ({page.url})!")
            success = True
            break

        # Revisar si hay modal 'Turn on'
        turn_on_btn = page.locator("button:has-text('Turn on')").first
        if turn_on_btn.count() and turn_on_btn.is_visible():
            print("   -> Modal detectado: Clic en 'Turn on'...")
            turn_on_btn.click()
            time.sleep(3)
            p_btn = page.locator("button:has-text('Post'), button:has-text('Publicar')").filter(has_not_text="schedule").last
            if p_btn.count() and p_btn.is_visible() and p_btn.is_enabled():
                print("   -> Re-haciendo clic en Post tras aceptar Turn on...")
                p_btn.click()
                time.sleep(4)
            continue

        # Revisar si hay modal 'Post now'
        post_now_btn = page.locator("button:has-text('Post now')").first
        if post_now_btn.count() and post_now_btn.is_visible():
            print("   -> Modal detectado: Clic en 'Post now'...")
            post_now_btn.click()
            time.sleep(5)
            continue

        # Revisar si hay botón Post
        post_btn = page.locator("button:has-text('Post'), button:has-text('Publicar')").filter(has_not_text="schedule").last
        if post_btn.count() and post_btn.is_visible():
            if post_btn.is_enabled():
                print(f"   -> Clic en botón Post habilitado (intento {step+1})...")
                post_btn.scroll_into_view_if_needed()
                post_btn.click()
                time.sleep(4)
            else:
                print(f"   -> Botón Post visible pero aún deshabilitado (procesando upload/checks)... ({step+1})")
                time.sleep(4)
        else:
            print(f"   -> Esperando procesamiento... ({step+1})")
            time.sleep(4)

    time.sleep(5)
    page.screenshot(path=os.path.join(HERE, f"tiktok_dia_{DAY:02d}_published.png"))
    context.storage_state(path=state_path)
    browser.close()

    if success:
        print(f"🎉 ¡VIDEO DEL DÍA {DAY} PUBLICADO CON ÉXITO EN TIKTOK!")
    else:
        print(f"⚠️ Proceso terminado. Revisa captura en tiktok_dia_{DAY:02d}_published.png")
    print("🏁 Fin del proceso.")
