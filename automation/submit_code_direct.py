import os
import sys
import time
from playwright.sync_api import sync_playwright

if sys.stdout and hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", line_buffering=True)

code = "254364"
if len(sys.argv) > 1:
    code = sys.argv[1].strip()

HERE = os.path.dirname(os.path.abspath(__file__))
state_path = os.path.join(HERE, ".browser_profile", "instagram_state.json")

print(f"🔓 [Instagram] Desbloqueando con código {code}...")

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

    # Buscar todos los elementos editables
    print("Buscando caja de texto para el código...")
    all_inputs = page.locator("input, textarea, div[contenteditable='true'], div[role='textbox']").all()
    print(f"Elementos encontrados: {len(all_inputs)}")

    target_input = None
    for i, inp in enumerate(all_inputs):
        placeholder = inp.get_attribute("placeholder") or ""
        print(f"[{i}] tag={inp.evaluate('e => e.tagName')} placeholder='{placeholder}'")
        if "code" in placeholder.lower() or "digit" in placeholder.lower() or inp.get_attribute("type") in ["tel", "text", "number"]:
            target_input = inp
            break

    if not target_input and len(all_inputs) > 0:
        target_input = all_inputs[0]

    if target_input:
        print(f"Escribiendo código '{code}'...")
        target_input.click()
        target_input.fill(code)
        time.sleep(1)

        page.screenshot(path=os.path.join(HERE, "ig_code_entered.png"))

        # Clic en Next
        next_btn = page.locator("div[role='button']:has-text('Next'), button:has-text('Next')").first
        if next_btn.count():
            print("Haciendo clic en Next...")
            next_btn.click()
            print("Esperando procesamiento de Meta (10s)...")
            time.sleep(10)

            page.screenshot(path=os.path.join(HERE, "ig_account_unlocked_final.png"))
            print("URL final:", page.url)
            print("Texto en pantalla:", page.inner_text("body")[:300].replace("\n", " "))
            context.storage_state(path=state_path)
            print("🎉 ¡PROCESO DE DESBLOQUEO EJECUTADO!")
    else:
        print("❌ No se encontró ningún campo para escribir.")

    browser.close()
