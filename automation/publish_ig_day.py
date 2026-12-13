import os
import sys
import time
from playwright.sync_api import sync_playwright

if sys.stdout and hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", line_buffering=True)

if len(sys.argv) < 2:
    print("❌ Uso: py publish_ig_day.py <NUMERO_DIA> [--cine]")
    sys.exit(1)

DAY = int(sys.argv[1])
USE_CINE = "--cine" in sys.argv

HERE = os.path.dirname(os.path.abspath(__file__))
state_path = os.path.join(HERE, ".browser_profile", "instagram_state.json")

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
    caption_base = f.read().strip()

# Formatear caption para Instagram con CTA claro
caption = f"""{caption_base}

🏛 Día {DAY} de 90. Entrena tu comunicación 5 min al día. Prueba los primeros 7 días gratis en el link de la bio.

#comunicacion #oratoria #lenguajecorporal #estoicismo #escuchaactiva #autocontrol #liderazgo #stoicom"""

print(f"📷 [Instagram Publisher] Publicando Reel DÍA {DAY}...")
print(f"📁 Video: {video_path}")
print(f"📝 Caption:\n{caption}\n")

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    context = browser.new_context(
        storage_state=state_path,
        viewport={'width': 1280, 'height': 850},
        user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36"
    )
    page = context.new_page()
    print("0. Abriendo instagram.com...")
    try:
        page.goto('https://www.instagram.com/', wait_until='commit', timeout=45000)
    except Exception as e:
        print(f"   Aviso en goto: {e}")

    # Esperar a que la interfaz cargue pasando el splash de Meta
    print("   Esperando interfaz de Instagram...")
    create_btn = page.locator("svg[aria-label='Post'], svg[aria-label='New post'], svg[aria-label='Nuevo post'], svg[aria-label='Crear'], svg[aria-label='Create']").first
    for i in range(40):
        time.sleep(2)
        for modal_text in ['Not now', 'Not Now', 'Ahora no', 'Cancel', 'Cancelar', 'Save info', 'Save Info']:
            m = page.locator(f"button:has-text('{modal_text}'), div[role='button']:has-text('{modal_text}')").first
            if m.is_visible():
                print(f"   Descartando modal: {modal_text}")
                m.click()
                time.sleep(2)
                break
        if create_btn.is_visible():
            print(f"   Botón Crear visible después de {(i+1)*2}s.")
            break
        if (i + 1) % 5 == 0:
            print(f"   Esperando que cargue Instagram... ({(i+1)*2}s)")

    # Clic en Crear (+)
    print("1. Clic en Crear (+)...")
    create_btn.click(force=True)
    time.sleep(3)

    # Subir archivo
    print(f"2. Subiendo video: {video_path}...")
    page.set_input_files("input[type='file']", video_path)
    time.sleep(4)

    ok_btn = page.query_selector("button:has-text('OK')")
    if ok_btn:
        ok_btn.click()
        time.sleep(1)

    # Next 1
    print("3. Clic en Siguiente (1)...")
    page.locator("div[role='button']:has-text('Next'), div[role='button']:has-text('Siguiente')").click()
    time.sleep(3)

    # Next 2
    print("4. Clic en Siguiente (2)...")
    page.locator("div[role='button']:has-text('Next'), div[role='button']:has-text('Siguiente')").click()
    time.sleep(3)

    # Escribir caption
    print("5. Escribiendo caption...")
    caption_box = page.locator("div[aria-label='Write a caption...'], div[contenteditable='true']").first
    caption_box.click()
    time.sleep(1)
    caption_box.fill(caption)
    time.sleep(1)

    # Quitar foco
    header_title = page.locator("h1:has-text('New reel'), div:has-text('New reel'), h1:has-text('Nuevo reel')").first
    if header_title.count():
        header_title.click()
        time.sleep(1)

    # Clic en Share
    print("6. Clic en Compartir (Share)...")
    share_button = page.locator("div[role='button']:has-text('Share'), div[role='button']:has-text('Compartir')").last
    print("   Texto del botón:", share_button.inner_text())
    share_button.click()

    print("7. Esperando procesamiento y confirmación de Instagram...")
    success = False
    for i in range(80):
        time.sleep(5)
        print(f"   Subiendo y procesando video... ({(i+1)*5}s)")
        body_text = page.locator("body").inner_text()
        if (page.query_selector("span:has-text('Your reel has been shared')") or 
            page.query_selector("span:has-text('Se ha compartido tu reel')") or 
            page.query_selector("text='Your reel has been shared.'") or
            page.query_selector("text='Shared reel'") or
            page.query_selector("div:has-text('Shared reel')") or
            page.query_selector("img[alt='Animated checkmark']") or
            "Your reel has been shared" in body_text or
            "Se ha compartido tu reel" in body_text or
            "Your post has been shared" in body_text or
            "Se ha compartido tu publicación" in body_text):
            print(f"🎉 ¡CONFIRMACIÓN RECIBIDA: Reel Día {DAY} publicado exitosamente en Instagram!")
            success = True
            break

    screenshot_path = os.path.join(HERE, f"ig_dia_{DAY:02d}_success.png")
    page.screenshot(path=screenshot_path)
    context.storage_state(path=state_path)
    browser.close()
    if success:
        print(f"✅ Instagram Reel Día {DAY} completado con éxito.")
        try:
            from cleanup_supabase_published import remove_days_from_supabase
            remove_days_from_supabase({DAY})
        except Exception as e:
            print(f"⚠️ No se pudo limpiar Día {DAY} en Supabase: {e}")
    else:
        print(f"⚠️ Proceso finalizado. Revisa la captura en {screenshot_path}")
