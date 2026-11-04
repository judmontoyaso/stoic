import os
import sys
import time
from playwright.sync_api import sync_playwright

if sys.stdout and hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", line_buffering=True)

HERE = os.path.dirname(os.path.abspath(__file__))
state_path = os.path.join(HERE, ".browser_profile", "tiktok_state.json")

print("🔍 [TikTok Growth] Probando búsqueda de contenido en el nicho #oratoria...")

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
    page.add_init_script("Object.defineProperty(navigator, 'webdriver', {get: () => undefined})")

    # Búsqueda directa del hashtag o palabra clave
    search_url = "https://www.tiktok.com/search?q=oratoria%20y%20comunicacion"
    print(f"1. Navegando a {search_url}...")
    page.goto(search_url, wait_until="domcontentloaded", timeout=30000)
    time.sleep(6)

    page.screenshot(path=os.path.join(HERE, "tiktok_search_results.png"))
    print("   Captura guardada en tiktok_search_results.png")

    # Buscar enlaces a videos
    video_links = page.locator("a[href*='/video/']").all()
    print(f"   Videos encontrados: {len(video_links)}")
    
    unique_urls = []
    for link in video_links[:8]:
        href = link.get_attribute("href")
        if href and href not in unique_urls:
            unique_urls.append(href)
            print(f"   - {href}")

    browser.close()
    print("✅ Prueba completada.")
