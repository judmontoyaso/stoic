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
    
    # Click comments tab directly by text or coordinates
    # In the screenshot, "Comments" tab header is around x=780, y=110
    comments_tab = page.locator("text='Comments'").first
    print("Comments found:", comments_tab.count())
    if comments_tab.count():
        comments_tab.click()
        time.sleep(3)
        page.screenshot(path=os.path.join(HERE, "tiktok_tab_clicked.png"))

    browser.close()
