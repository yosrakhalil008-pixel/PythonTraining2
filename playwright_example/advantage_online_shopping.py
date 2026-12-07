from playwright.sync_api import sync_playwright, expect

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()
    page.goto("https://advantageonlineshopping.com/#/")

    user_details = page.locator("[id='menuUser']")
    user_details.click()

    user_button = page.get_by_role("link", name="Username")
    user_button.click()
    user_button.fill("Yusra")

    password_button = page.get_by_role("link", name="Password")
    password_button.click()
    password_button.fill("123456789")

    sign_in_button = page.locator("[id='sign_in_btn']")
    sign_in_button.click()



    print (f"Page URL: {page.url}")

    browser.close()