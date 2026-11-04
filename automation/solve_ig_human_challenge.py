import os
import sys
import time
from dotenv import load_dotenv
from google import genai
from playwright.sync_api import sync_playwright

if sys.stdout and hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", line_buffering=True)

HERE = os.path.dirname(os.path.abspath(__file__))
load_dotenv(os.path.join(HERE, ".env"))

client = genai.Client(api_key=os.environ.get("GEMINI_API_KEY"))
state_path = os.path.join(HERE, ".browser_profile", "instagram_state.json")

print("🤖 [Instagram AI Solver] Iniciando desbloqueo automático...")

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    context = browser.new_context(
        storage_state=state_path,
        viewport={'width': 1280, 'height': 850},
        user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122.0.0.0 Safari/537.36"
    )
    page = context.new_page()
    page.goto("https://www.instagram.com/stoicomapp/", wait_until="networkidle", timeout=30000)
    time.sleep(3)

    # 1. Si hay botón Continue inicial
    continue_btn = page.locator("div[role='button']:has-text('Continue'), button:has-text('Continue')").first
    if continue_btn.count():
        print("1. Haciendo clic en Continue...")
        continue_btn.click()
        time.sleep(4)

    for attempt in range(1, 4):
        print(f"\n--- Intento {attempt} de 3 ---")
        captcha_img = page.locator("img[src*='captcha']").first
        if not captcha_img.count():
            print("No hay captcha en pantalla. Comprobando si el perfil ya está desbloqueado...")
            break

        captcha_crop_path = os.path.join(HERE, f"ig_captcha_attempt_{attempt}.png")
        captcha_img.screenshot(path=captcha_crop_path)
        print("Imagen de dígitos capturada.")

        with open(captcha_crop_path, "rb") as f:
            img_bytes = f.read()

        res = client.models.generate_content(
            model="gemini-3.8-flash",
            contents=[
                "Read and transcribe the distorted printed digits in this image. Output only the digits, nothing else.",
                genai.types.Part.from_bytes(data=img_bytes, mime_type="image/png")
            ]
        )
        digits = "".join(filter(str.isalnum, res.text.strip()))
        print(f"Dígitos detectados por Gemini: '{digits}'")

        textarea = page.locator("textarea").first
        if textarea.count():
            textarea.fill(digits)
            time.sleep(1)

            next_btn = page.locator("div[role='button']:has-text('Next')").first
            if next_btn.count():
                print("Haciendo clic en Next...")
                next_btn.click()
                time.sleep(7)

                # Verificar si se superó la prueba
                if "suspended" not in page.url and not page.locator("img[src*='captcha']").count():
                    print("🎉 ¡Reto superado exitosamente!")
                    break
                else:
                    print("Comprobando resultado del intento...")
        else:
            print("No se encontró textarea.")
            break

    page.screenshot(path=os.path.join(HERE, "ig_after_solve_loop.png"))
    print("\nURL final:", page.url)
    print("Texto en pantalla:", page.inner_text("body")[:300].replace("\n", " "))
    context.storage_state(path=state_path)
    browser.close()
    print("🏁 Fin del proceso de resolución.")
