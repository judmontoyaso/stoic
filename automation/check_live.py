import os
import time
from playwright.sync_api import sync_playwright

HERE = os.path.dirname(os.path.abspath(__file__))
tt_state = os.path.join(HERE, '.browser_profile', 'tiktok_state.json')

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True, args=['--disable-blink-features=AutomationControlled'])
    ctx_tt = browser.new_context(storage_state=tt_state, viewport={'width': 1280, 'height': 850})
    page_tt = ctx_tt.new_page()
    page_tt.goto('https://www.tiktok.com/@stoicom.app', wait_until='domcontentloaded', timeout=30000)
    try:
        page_tt.wait_for_selector('[data-e2e="user-post-item"]', timeout=15000)
    except Exception as e:
        print(f"Selector wait warning: {e}")
    time.sleep(4)
    page_tt.screenshot(path=os.path.join(HERE, 'confirm_tt_profile.png'))
    
    # Also get the post titles / captions if possible
    items = page_tt.query_selector_all('[data-e2e="user-post-item"]')
    print(f"Total video items visible on TikTok: {len(items)}")
    
    ctx_tt.close()
    browser.close()
print("Done TikTok check.")
