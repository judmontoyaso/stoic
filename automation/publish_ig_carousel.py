import os
import sys
import time
from playwright.sync_api import sync_playwright

if sys.stdout and hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", line_buffering=True)

HERE = os.path.dirname(os.path.abspath(__file__))
state_path = os.path.join(HERE, ".browser_profile", "instagram_state.json")

# Carpeta del carrusel (por defecto dia_01)
folder_name = sys.argv[1] if len(sys.argv) > 1 else "dia_01"
carousel_dir = os.path.join(HERE, "output", "carruseles", folder_name)

if not os.path.exists(carousel_dir):
    print(f"❌ Error: No existe {carousel_dir}")
    sys.exit(1)

# Obtener todas las imágenes en orden
images = [
    os.path.abspath(os.path.join(carousel_dir, f))
    for f in sorted(os.listdir(carousel_dir))
    if f.endswith(".jpg") or f.endswith(".png")
]

caption_file = os.path.join(carousel_dir, "caption.txt")
with open(caption_file, "r", encoding="utf-8") as f:
    base_caption = f.read().strip()

caption = f"""{base_caption}

🏛 Desliza para ver el ejercicio completo.
👉 Entrena tu comunicación y presencia en 5 min al día. Prueba los primeros 7 días gratis en el link de la bio.

#comunicacion #oratoria #lenguajecorporal #estoicismo #escuchaactiva #autocontrol #liderazgo #stoicom #carrusel"""

print(f"📸 [Instagram Carousel] Publicando carrusel '{folder_name}'...")
print(f"🖼️ {len(images)} imágenes encontradas:")
for img in images:
    print(f"   - {os.path.basename(img)}")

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

    print("0. Abriendo instagram.com...")
    page.goto("https://www.instagram.com/", wait_until="commit", timeout=45000)

    # Esperar interfaz
    print("   Esperando interfaz de Instagram...")
    create_btn = page.locator("svg[aria-label='Post'], svg[aria-label='New post'], svg[aria-label='Nuevo post'], svg[aria-label='Crear'], svg[aria-label='Create']").first
    for i in range(25):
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

    # Clic en Crear (+)
    print("1. Clic en Crear (+)...")
    create_btn.click(force=True)
    time.sleep(3)

    # Subir imágenes como carrusel
    print(f"2. Subiendo {len(images)} imágenes...")
    file_input = page.locator("input[type='file']").first
    file_input.set_input_files(images)
    time.sleep(5)

    # Ajustar crop a 4:5 u Original si es necesario
    print("3. Verificando proporción 4:5...")
    crop_btn = page.locator("button:has(svg[aria-label='Select crop']), button:has(svg[aria-label='Seleccionar recorte'])").first
    if crop_btn.count() and crop_btn.is_visible():
        crop_btn.click()
        time.sleep(1)
        ratio_btn = page.locator("button:has-text('4:5'), button:has-text('Original')").first
        if ratio_btn.count():
            ratio_btn.click()
            time.sleep(1)

    # Clic en Siguiente (1)
    print("4. Clic en Siguiente (1)...")
    next_btn = page.locator("div[role='button']:has-text('Next'), div[role='button']:has-text('Siguiente')").first
    next_btn.click()
    time.sleep(3)

    # Clic en Siguiente (2)
    print("5. Clic en Siguiente (2)...")
    next_btn = page.locator("div[role='button']:has-text('Next'), div[role='button']:has-text('Siguiente')").first
    next_btn.click()
    time.sleep(3)

    # Escribir caption
    print("6. Escribiendo caption...")
    caption_box = page.locator("div[aria-label='Write a caption...'], div[aria-label='Escribe un pie de foto...'], div[contenteditable='true']").first
    if caption_box.count():
        caption_box.click()
        time.sleep(1)
        page.keyboard.insert_text(caption)
        time.sleep(2)
        print("   Caption ingresado.")

    # Clic en Share
    print("7. Clic en Compartir (Share)...")
    share_button = page.locator("div[role='button']:has-text('Share'), div[role='button']:has-text('Compartir')").last
    print("   Texto del botón:", share_button.inner_text())
    share_button.click()

    # Esperar confirmación
    print("8. Esperando confirmación de publicación...")
    success = False
    for i in range(40):
        time.sleep(3)
        body_text = page.locator("body").inner_text()
        if any(w in body_text for w in [
            "Your post has been shared",
            "Se ha compartido tu publicación",
            "Your reel has been shared",
            "Se ha compartido tu reel",
            "Shared post",
            "Shared reel"
        ]) or page.query_selector("img[alt='Animated checkmark']"):
            print(f"🎉 ¡CONFIRMACIÓN RECIBIDA: Carrusel '{folder_name}' publicado exitosamente en Instagram tras {(i+1)*3}s!")
            success = True
            break
        print(f"   Procesando... ({(i+1)*3}s)")

    screenshot_path = os.path.join(HERE, f"ig_carrusel_{folder_name}_success.png")
    page.screenshot(path=screenshot_path)
    context.storage_state(path=state_path)
    browser.close()

    if success:
        print(f"✅ Instagram Carrusel '{folder_name}' completado con éxito.")
    else:
        print(f"⚠️ Proceso finalizado. Revisa captura en {screenshot_path}")
