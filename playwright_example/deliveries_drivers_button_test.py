
from playwright.sync_api import sync_playwright, expect

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()

    page.goto("https://parcel-pulse-and-pilots.lovable.app/drivers")


    drivers_button_clickable = page.inner_text("[id='nav-drivers']")

    print(drivers_button_clickable)
    current_url = page.url


    print(f"Page URL = {page.url}")
    browser.close()

