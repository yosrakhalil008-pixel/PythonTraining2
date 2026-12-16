#page_2
class FootLockerPage2:
    def __init__(self, page) -> None:
        self.page = page

    def open_page_two(self) -> None:
        self.page.goto("https://www.footlocker.co.uk/en/search?query=nike")

    def new_page(self):
        self.page.fill("input[type='text']", "nike")
        return self.page

    def appeared_message(self):
        nike_searching=self.page.get_by_text("Showing 1552 results for nike")
        if nike_searching == "Showing 1552 results for nike" :
            print("nike search ended")
        return nike_searching


