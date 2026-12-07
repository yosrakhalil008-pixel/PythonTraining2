from playwright.sync_api import sync_playwright, expect

from qa1 import first_name

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()

    page.goto("https://parcel-pulse-and-pilots.lovable.app/drivers")
    Browser_drivers = page.get_by_role("button",name="Browser drivers")
    Browser_drivers.click()

    add_driver_button = page.get_by_role("button",name="+ Add driver")
    add_driver_button.click()

    first_name_button= page.locator("[id='driver-firstName']")
    first_name_button.click()
    first_name_button.fill("Yusra")

    last_name_button = page.locator("[id='driver-lastName']")
    last_name_button.click()
    last_name_button.fill("Khalil")

    license_button = page.locator("[id='driver-license']")
    license_button.click()
    license_button.fill("1234t")

    area_button = page.locator("[class='grid place-content-center peer h-4 w-4 shrink-0 rounded-sm border border-primary shadow cursor-pointer focus-visible:outline-none focus-visible:ring-1 focus-visible:ring-ring disabled:cursor-not-allowed disabled:opacity-50 data-[state=checked]:bg-primary"
                                          " data-[state=checked]:text-primary-foreground driver-area-checkbox']")
    area_button.select_option("Center")

    time_period_button = page.locator("[id='driver-period-day']")
    time_period_button.select_option("1")

    availability_button = page.locator("[id='driver-availability']")
    availability_button.select_option("1")

    save_button = page.locator("[id='driver-save']")

    print(f"Page URL = {page.url}")
    browser.close()

