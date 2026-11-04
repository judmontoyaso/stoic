import os
import time
from playwright.sync_api import sync_playwright

HERE = os.path.dirname(os.path.abspath(__file__))
state_path = os.path.join(HERE, ".browser_profile", "tiktok_state.json")

with sync_playwright() as p:
    browser = p.chromium.launch(
        headless=True,
        args=["--disable-blink-features=AutomationControlled"]
    )
    context = browser.new_context(
        storage_state=state_path,
        viewport={'width': 1280, 'height': 900},
        user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36"
    )
    page = context.new_page()
    page.add_init_script("Object.defineProperty(navigator, 'webdriver', {get: () => undefined})")

    url = "https://www.tiktok.com/tiktokstudio/upload"
    print(f"Navigating to {url}...")
    page.goto(url, wait_until="commit", timeout=30000)

    found = False
    for i in range(15):
        time.sleep(2)
        fi = page.locator("input[type='file']")
        if fi.count():
            print(f"Found file input after {(i+1)*2}s in main page!")
            found = True
            break
        for f in page.frames:
            if f.locator("input[type='file']").count():
                print(f"Found file input in iframe after {(i+1)*2}s!")
                found = True
                break
        if found:
            break
        print(f"Waiting for upload input... ({(i+1)*2}s)")

    page.screenshot(path=os.path.join(HERE, "tiktok_studio_inspect.png"))
    browser.close()
    print("Done inspection.")
