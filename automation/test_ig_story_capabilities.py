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
    
    # 1. Test mobile emulation for Story button
    device = p.devices['iPhone 14']
    context = browser.new_context(
        **device,
        storage_state=state_path
    )
    page = context.new_page()
    print("Abriendo Instagram en emulacion movil...")
    try:
        page.goto("https://www.instagram.com/", wait_until="commit", timeout=30000)
    except Exception as e:
        print("Aviso mobile goto:", e)

    time.sleep(6)
    page.screenshot(path=os.path.join(HERE, "ig_mobile_home.png"))
    
    # Check for story elements
    story_locators = [
        "svg[aria-label*='Story']",
        "svg[aria-label*='Historia']",
        "div[role='button']:has-text('Your story')",
        "div[role='button']:has-text('Tu historia')",
        "button:has-text('Your story')",
        "button:has-text('Tu historia')",
        "button:has-text('Add to story')",
        "input[type='file'][accept*='image']"
    ]
    
    print("\n--- Buscando elementos de Historia ---")
    for sel in story_locators:
        cnt = page.locator(sel).count()
        print(f"Locator '{sel}': {cnt} encontrados")

    context.close()
    browser.close()
    print("Test mobile completado.")
