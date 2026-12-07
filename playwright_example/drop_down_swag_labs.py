from playwright.sync_api import sync_playwright, expect

from playwright_example.utils import Utils

utils = Utils()
utils.start_test("https://www.saucedemo.com/")
with ((sync_playwright() as p)):
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()
    page.goto("https://www.saucedemo.com/")
    user = page.query_selector_all("[class='input_error form_input']")[0]
    user.fill("standard_user")
    password= page.locator("[id='password']")
    password. fill("secret_sauce")
    # get locator by name even we by ID for training only
    # login_button = page.locator("[name='login-button']")
    login_button = page.get_by_text("Login")
    login_button.click()
    expect(page,message="failed to navigate to inventory page").to_have_url("https://www.saucedemo.com/inventory.html", timeout=5000)


    current_url = page.url

    assert current_url == "https://www.saucedemo.com/inventory.html", "Login failed due to incorrect URL"
    sorting_button = page.locator("[class='product_sort_container']")
    sorting_button.select_option("Price (low to high)")



    prices = page.query_selector_all("[class='inventory_item_price']")
    new_prices=[]
    for price in prices :
        text = price.inner_text()
        new_price = text.replace("$", "")
        int_new_price = float(new_price)
        the_new_price=int_new_price + 2
        str_new_price = str(the_new_price)
        doll_new_price = str_new_price.__add__("$")
        nprice = new_prices.append(doll_new_price)
    print(new_prices)

    print(f"Page URL = {page.url}")
    browser.close()
