from playwright.sync_api import sync_playwright, expect

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()
    page.goto("https://www.starbucks.com/gift")

    gift_card_link = page.get_by_role("link", name="Gift Cards")
    gift_card_link.click()

    assert gift_card_link == "https://www.starbucks.com/gift" , "unsuccessful"

    # expect(page).to_have_title("Electronics, Cars, Fashion, Collectibles, Coupons and More | eBay")

    # assert page.title()== r"Electronics, Cars, Fashion, Collectibles, Coupons and More | eBay"
    # search = page.locator('#gh-ac')

    print (f"Page URL: {page.url}")

    browser.close()