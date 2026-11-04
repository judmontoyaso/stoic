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
    context = browser.new_context(storage_state=state_path, viewport={'width': 1280, 'height': 850})
    page = context.new_page()
    page.goto('https://www.instagram.com/stoicomapp/', wait_until='networkidle')
    time.sleep(3)

    # Click country button
    btn = page.locator("div[role='button']").filter(has_text="+").first
    print("Country button:", btn.inner_text() if btn.count() else "None")
    btn.click()
    time.sleep(2)

    # Find the search box and type Colombia
    # Let's inspect all inputs inside the dialog
    inputs = page.locator("input, textarea").all()
    print("Inputs in dialog:", len(inputs))
    for i, inp in enumerate(inputs):
        print(i, inp.get_attribute("placeholder"), inp.get_attribute("type"))

    # Type Colombia in the first input (Search box)
    if inputs:
        inputs[0].fill("Colombia")
        time.sleep(2)
        page.screenshot(path=os.path.join(HERE, "ig_modal_filtered.png"))

        # Find the row for Colombia (+57)
        rows = page.locator("text='Colombia'").all()
        print("Colombia rows:", len(rows))
        for r in rows:
            print("Row:", r.inner_text())

        # Click with force=True on the leaf element
        page.locator("span:text-is('Colombia'), div:text-is('Colombia')").first.click(force=True)
        time.sleep(2)

        page.screenshot(path=os.path.join(HERE, "ig_after_colombia_select.png"))

    browser.close()
