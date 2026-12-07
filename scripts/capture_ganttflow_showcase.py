"""Capture the actual validated public HTML laboratory, never the native PBIVIZ."""
from pathlib import Path
from playwright.sync_api import sync_playwright

ROOT = Path("ganttflow")
with sync_playwright() as p:
    browser = p.chromium.launch()
    for width, height, name in [(1440, 1100, "lab-preview.png"), (390, 900, "lab-mobile.png")]:
        page = browser.new_page(viewport={"width": width, "height": height}, device_scale_factor=1)
        page.goto("http://127.0.0.1:8765/ganttflow/", wait_until="networkidle")
        assert page.locator("#lab-count").inner_text() == "27"
        assert page.locator("#lab-delayed").inner_text() == "2"
        assert page.locator("#lab-progress").inner_text() == "47%"
        assert page.evaluate("document.documentElement.scrollWidth <= innerWidth+1")
        page.locator(".lab-shell").screenshot(path=str(ROOT / name), animations="disabled")
        assert (ROOT / name).stat().st_size > 10000
        print(f"CAPTURE PASS {width}px {name}")
        page.close()
    browser.close()
