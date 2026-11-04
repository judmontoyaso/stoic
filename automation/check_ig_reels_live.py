import os
import time
from playwright.sync_api import sync_playwright

HERE = os.path.dirname(os.path.abspath(__file__))
state_path = os.path.join(HERE, ".browser_profile", "instagram_state.json")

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
    url = "https://www.instagram.com/stoicomapp/reels/"
    print(f"Abriendo {url}...")
    try:
        page.goto(url, wait_until="commit", timeout=40000)
    except Exception as e:
        print(f"Aviso en carga: {e}")

    print("Esperando que cargue el perfil...")
    for i in range(25):
        time.sleep(2)
        if page.locator("main, article, header section").count():
            print(f"Perfil listo tras {(i+1)*2}s.")
            time.sleep(3)
            break
        print(f"Cargando perfil... ({(i+1)*2}s)")

    screenshot_path = os.path.join(HERE, "ig_reels_live_check.png")
    page.screenshot(path=screenshot_path)
    print(f"Captura guardada en {screenshot_path}")
    browser.close()
