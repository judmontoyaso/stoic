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
    
    # Print elements with data-e2e
    elements = page.evaluate("""() => {
        return Array.from(document.querySelectorAll('[data-e2e]')).map(el => ({
            tag: el.tagName,
            e2e: el.getAttribute('data-e2e') || '',
            text: (el.innerText || '').slice(0, 30),
            visible: el.offsetParent !== null
        }));
    }""")
    for el in elements:
        if any(k in el['e2e'].lower() for k in ['comment', 'like', 'share', 'tab']):
            print(el)
            
    browser.close()
