import os
import sys
import time
import requests
from playwright.sync_api import sync_playwright

if sys.stdout and hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", line_buffering=True)

HERE = os.path.dirname(os.path.abspath(__file__))
state_path = os.path.join(HERE, ".browser_profile", "instagram_state.json")

# Imagen 4x5 de la cita 4
image_path = os.path.abspath(os.path.join(HERE, "output", "quotes", "04_post_4x5.jpg"))
if not os.path.exists(image_path):
    print(f"❌ Error: No existe {image_path}")
    sys.exit(1)

caption = """Nadie te va a decir que interrumpes. Simplemente te cuentan menos cada vez.

Interrumpir no siempre nace de la mala educación; suele nacer de la impaciencia mental y la urgencia de responder antes de que el otro termine.

El costo es invisible pero demoledor: las personas dejan de abrirse contigo y reducen sus palabras a lo superficial. Quien domina el silencio gana acceso a lo que nadie más escucha.

🏛 Día 21 de 90. Entrena tu escucha activa y autocontrol comunicativo en 5 min al día.
👉 Empieza los primeros 7 días gratis en el enlace de la bio.

#comunicacion #oratoria #lenguajecorporal #estoicismo #escuchaactiva #stoicom #liderazgo #autocontrol #asertividad"""

print("📷 [Instagram Post] Publicando imagen con frase en el Feed...")
print(f"📁 Imagen: {image_path}")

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
    try:
        page.goto('https://www.instagram.com/', wait_until='commit', timeout=45000)
    except Exception as e:
        print(f"   Aviso en goto: {e}")

    # Esperar interfaz
    print("   Esperando interfaz de Instagram...")
    create_btn = page.locator("svg[aria-label='New post'], svg[aria-label='Nuevo post']").first
    for i in range(25):
        time.sleep(2)
        for modal_text in ['Save', 'Save info', 'Save Info', 'Not now', 'Not Now', 'Ahora no', 'Guardar']:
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

    # Subir imagen
    print(f"2. Subiendo imagen: {image_path}...")
    page.set_input_files("input[type='file']", image_path)
    time.sleep(4)

    # Ajustar crop a 4:5 u Original
    print("3. Ajustando proporción a 4:5...")
    crop_btn = page.locator("button:has(svg[aria-label='Select crop']), button:has(svg[aria-label='Seleccionar recorte'])").first
    if crop_btn.count() and crop_btn.is_visible():
        crop_btn.click()
        time.sleep(1)
        # Seleccionar 4:5
        ratio_4_5 = page.locator("button:has-text('4:5'), button:has-text('Original')").first
        if ratio_4_5.count():
            ratio_4_5.click()
            time.sleep(1)

    # Clic en Siguiente (1)
    print("4. Clic en Siguiente (1)...")
    page.locator("div[role='button']:has-text('Next'), div[role='button']:has-text('Siguiente')").click()
    time.sleep(3)

    # Clic en Siguiente (2)
    print("5. Clic en Siguiente (2)...")
    page.locator("div[role='button']:has-text('Next'), div[role='button']:has-text('Siguiente')").click()
    time.sleep(3)

    # Escribir caption
    print("6. Escribiendo caption...")
    caption_box = page.locator("div[aria-label='Write a caption...'], div[contenteditable='true']").first
    caption_box.click()
    time.sleep(1)
    caption_box.fill(caption)
    time.sleep(1)

    # Clic en Share
    print("7. Clic en Compartir (Share)...")
    share_button = page.locator("div[role='button']:has-text('Share'), div[role='button']:has-text('Compartir')").last
    print("   Texto del botón:", share_button.inner_text())
    share_button.click()

    print("8. Esperando confirmación de Instagram...")
    success = False
    for i in range(30):
        time.sleep(3)
        print(f"   Procesando publicación... ({(i+1)*3}s)")
        if (page.query_selector("span:has-text('Your post has been shared')") or 
            page.query_selector("span:has-text('Se ha compartido tu publicación')") or 
            page.query_selector("text='Your post has been shared.'") or
            page.query_selector("text='Shared post'") or
            page.query_selector("div:has-text('Shared post')") or
            page.query_selector("img[alt='Animated checkmark']")):
            print("🎉 ¡CONFIRMACIÓN RECIBIDA: Publicación con frase compartida exitosamente!")
            success = True
            break

    screenshot_path = os.path.join(HERE, "ig_post_quote_success.png")
    page.screenshot(path=screenshot_path)
    context.storage_state(path=state_path)
    browser.close()
    if success:
        print("✅ Post con imagen y frase completado con éxito.")
        try:
            from cleanup_supabase_published import remove_quotes_from_supabase
            base = os.path.basename(image_path)[:3]
            if base.endswith("_"):
                remove_quotes_from_supabase((base,))
        except Exception as e:
            print(f"⚠️ No se pudo limpiar frase en Supabase: {e}")
    else:
        print(f"⚠️ Proceso finalizado. Revisa captura en {screenshot_path}")
