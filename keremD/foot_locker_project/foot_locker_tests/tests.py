
from keremD.foot_locker_project.foot_locker_pages.pages import FootLockerPage
from keremD.foot_locker_project.foot_locker_pages.pages2 import FootLockerPage2
from playwright_example.ebay_link_test import search_button
#nothing

class TestFootLocker:
        def test_cookies_button(self,setup_playwright):
            page = setup_playwright
            page.goto("https://www.footlocker.co.uk/")
            homepage=FootLockerPage(page)
            cookies_foot_locker = homepage.verify_cookie_message_visible()
            assert homepage != "https://www.footlocker.co.uk/" , "something went wrong :("
            assert "Showing 1900" in cookies_foot_locker , "something went wrong :("
            print("test end")

        def test_eight_buttons(self,setup_playwright):
            page = setup_playwright
            page.goto("https://www.footlocker.co.uk/")
            homepage=FootLockerPage(page)
            len_1 = homepage.verify_eight_buttons()
            assert  len_1, "something went wrong :("
            print("test end")

        def test_search_button(self,setup_playwright):
            page = setup_playwright
            page.goto("https://www.footlocker.co.uk/")
            homepage=FootLockerPage(page)
            page_url=homepage.homepage()
            assert homepage=="https://www.footlocker.co.uk/" , "something went wrong :("
            assert search_button.click() == True , "something went wrong :("
            print(page_url)


        def test_nike_search(self,setup_playwright):
            page = setup_playwright
            page.goto("https://www.footlocker.co.uk/en/search?query=nike")
            homepage=FootLockerPage2(page)
            new_p= homepage.new_page()
            assert homepage =="https://www.footlocker.co.uk/en/search?query=nike" , "something went wrong :("
            print(new_p)

        def test_expected_message(self,setup_playright):
            page = setup_playright
            page.goto("https://www.footlocker.co.uk/")
            homepage=FootLockerPage2(page)
            true_message = homepage.appeared_message()
            assert true_message == "Showing 1552 results for nike" , "something went wrong :("
            print("test end")