from playwright.sync_api import Page

class BasePage:
    def __init__(self, page: Page):
        self.page = page

    def navigate_to(self, url: str):
        self.page.goto(url)
        return self

    def get_title(self) -> str:
        return self.page.title()

    def get_page_url(self) -> str:
        return self.page.url

