from playwright.sync_api import sync_playwright, expect

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()
    page.goto("https://www.saucedemo.com/")
    user = page.locator("[id='user-name']")
    user.fill("standard_user")
    password = page.locator("[id='password']")
    password.fill("secret_sauce")
    #get locator by name even if we have the ID , for training
    login = page.get_by_text("login")
    login.click()

    current_url = page.url

# assert = means what i expect
    #if our if happens i dont want what after the ","
    assert current_url == "https://www.saucedemo.com/inventory.html", "Login failed"
    if current_url == "https://www.saucedemo.com/inventory.html":
        print("login successful")
    else:
        print("login failed")
    # expect(page).to_have_title("Electronics, Cars, Fashion, Collectibles, Coupons and More | eBay")

    # assert page.title()== r"Electronics, Cars, Fashion, Collectibles, Coupons and More | eBay"
    # search = page.locator('#gh-ac')

    print (f"Page URL {current_url}")
    browser.close()