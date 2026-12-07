import time

from playwright.sync_api import sync_playwright, expect

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()

    page.goto("https://www.globalsqa.com/angularJs-protractor/BankingProject/")

    #recommended to select elements in ?
    expect(page.get_by_text("Bank Manager")).to_be_visible()

    current_url = page.url

    customer_login = page.get_by_text("Customer Login")
    customer_login.click()

    page.goto("https://www.globalsqa.com/angularJs-protractor/BankingProject/#/customer")

    time.sleep(3)
    your_name_button = page.locator("[id='userSelect']")
    your_name_button.select_option("Harry Potter")
    time.sleep(2)
    print(f"Page URL = {page.url}")
    browser.close()

