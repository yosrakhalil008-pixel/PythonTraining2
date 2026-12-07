from playwright.sync_api import sync_playwright, expect

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()
    page.goto("https://www.ebay.com/sch/ebayadvsearch")

    search_button = page.get_by_role("link", name="Search")
    search_button.click()

    assert search_button == "https://www.ebay.com/sch/ebayadvsearch" , "search failed"

    # expect(page).to_have_title("Electronics, Cars, Fashion, Collectibles, Coupons and More | eBay")

    # assert page.title()== r"Electronics, Cars, Fashion, Collectibles, Coupons and More | eBay"
    # search = page.locator('#gh-ac')

    print (f"Page URL: {page.url}")

    browser.close()