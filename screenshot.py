from playwright.sync_api import sync_playwright
import time

with sync_playwright() as p:
    browser = p.chromium.launch(
        args=[
            '--no-sandbox',
            '--disable-setuid-sandbox',
            '--disable-dev-shm-usage',
            '--disable-gpu',
            '--single-process'
        ]
    )
    page = browser.new_page(viewport={'width': 1400, 'height': 3000})
    page.goto('http://localhost:8000/index.html', wait_until='load')
    time.sleep(2)  # Wait for page to load
    page.screenshot(path='screenshot.png')
    browser.close()
    print("Screenshot saved to screenshot.png")
