import os
import sys
import time
from playwright.sync_api import sync_playwright

if sys.stdout and hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", line_buffering=True)

HERE = os.path.dirname(os.path.abspath(__file__))
state_path = os.path.join(HERE, ".browser_profile", "instagram_state.json")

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
    
    print("URL:", page.url)
    page.screenshot(path=os.path.join(HERE, "ig_suspended_screen.png"))
    
    # Inspect all interactive elements
    elements = page.evaluate("""() => {
        return Array.from(document.querySelectorAll('button, div[role="button"], a, input')).map(el => ({
            tag: el.tagName,
            role: el.getAttribute('role'),
            text: el.innerText.trim(),
            visible: el.offsetParent !== null
        }));
    }""")
    print("Elementos interactivos:")
    for el in elements:
        print(el)

    browser.close()
