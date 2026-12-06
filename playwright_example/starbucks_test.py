import time

from playwright.sync_api import sync_playwright, expect

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()

    page.goto("https://www.starbucks.com/")
    expect(page.get_by_text("GIFT CARDS")).to_be_visible()

    current_url = page.url

    gift_cards_button = page.get_by_role("link",name="Gift Cards")
    gift_cards_button.click()

    assert current_url == "https://www.starbucks.com/", "Login failed due to incorrect URL"

    check_balance_button = page.get_by_role("button",name="Check balance")
    check_balance_button.click()

    print(f"Page URL = {page.url}")
    browser.close()