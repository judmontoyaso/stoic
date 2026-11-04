import os
import time
from playwright.sync_api import sync_playwright

HERE = os.path.dirname(os.path.abspath(__file__))
state_path = os.path.join(HERE, ".browser_profile", "tiktok_state.json")

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    context = browser.new_context(storage_state=state_path, viewport={'width': 1280, 'height': 850})
    page = context.new_page()
    page.goto('https://www.tiktok.com/@modo.verbo/video/7686710407364480264', wait_until='domcontentloaded')
    time.sleep(4)
    
    print("Haciendo clic en [data-e2e='comment-icon']...")
    page.locator("[data-e2e='comment-icon']").click()
    time.sleep(3)
    
    page.screenshot(path=os.path.join(HERE, "tiktok_comment_panel_open.png"))
    print("Captura guardada en tiktok_comment_panel_open.png")
    
    # Inspect inputs inside comment panel
    inputs = page.evaluate("""() => {
        return Array.from(document.querySelectorAll('input, textarea, div[contenteditable], [data-e2e*="comment"]')).map(el => ({
            tag: el.tagName,
            e2e: el.getAttribute('data-e2e') || '',
            placeholder: el.getAttribute('placeholder') || '',
            contenteditable: el.getAttribute('contenteditable') || '',
            visible: el.offsetParent !== null
        }));
    }""")
    for inp in inputs:
        print(inp)
        
    browser.close()
