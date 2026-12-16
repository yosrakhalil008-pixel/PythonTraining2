#page_1
class FootLockerPage:
    def __init__(self, page) -> None:
        self.page = page

    def homepage(self) :
        self.page.goto("https://www.footlocker.co.uk/")
        return True

    def verify_cookie_message_visible(self):
        cookies_foot_locker= self.page.get_by_text("Showing 1900").first
        return cookies_foot_locker.inner_text()
    def verify_eight_buttons(self):
        buttons_list=[]
        eight_buttons = self.page.query_selector_all("[class*='font-body focus-visible:focus-style']")
        for button in eight_buttons:
            buttons_list.append(button.inner_text())
        len_1=len(buttons_list)
        if len_1==8:
            return True
        else:
            return False
    def verify_search_button(self):
        search_button= self.page.get_by_role("[id='HeaderSearch--desktop_search_query']")
        return search_button.inner_text()




