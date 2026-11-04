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
        user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36"
    )
    page = context.new_page()
    page.goto('https://www.instagram.com/', wait_until='networkidle')
    time.sleep(2)
    
    elements = page.query_selector_all("*")
    print(f"Total elements: {len(elements)}")
    for el in elements:
        try:
            txt = (el.inner_text() or "").strip()
            if txt in ["Continue", "Continuar"]:
                tag = el.evaluate("e => e.tagName")
                role = el.get_attribute("role")
                cls = el.get_attribute("class")
                print(f"MATCH: tag={tag}, role={role}, text='{txt}', class={cls}")
        except Exception:
            pass

    browser.close()
