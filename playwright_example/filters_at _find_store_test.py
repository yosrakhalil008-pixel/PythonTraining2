from playwright.sync_api import sync_playwright, expect

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()
    page.goto("https://www.starbucks.com/")
    print(f"Page URL: {page.url}")
    find_store_link = page.get_by_role("link" , name= "find a")
    find_store_text = find_store_link.inner_text()
    assert find_store_text== "Find a café", f"Find store text doesn't match expected : {find_store_text} "

    find_store_link.click()
    filter_button = page.get_by_role("button" , name= "filter" )
    filter_button.click()

    filter_header = page.locat("[id ='LOCATOR_FILTER_HEADING']")
    header_text = filter_header.inner_text()
    assert header_text== "Filters", "Filter header text doesn't match"



    browser.close()
    print("Test End")

