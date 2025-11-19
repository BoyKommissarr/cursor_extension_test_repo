from .base_page import BasePage

class IndexPage(BasePage):
    EMAIL_INPUT = "#Submitmail"
    EMAIL_BUTTON = "button:has-text('Submit email')"
    NAME_INPUT = "#Submitname"
    NAME_BUTTON = "button:has-text('Submit Name')"
    TEXT_ELEMENT = "#khamosh"

    def enter_email(self, email: str):
        self.page.fill(self.EMAIL_INPUT, email)
        return self

    def click_email_submit(self):
        self.page.click(self.EMAIL_BUTTON)
        return self

    def enter_name(self, name: str):
        self.page.fill(self.NAME_INPUT, name)
        return self

    def click_name_submit(self):
        self.page.click(self.NAME_BUTTON)
        return self

    def get_email_value(self) -> str:
        return self.page.input_value(self.EMAIL_INPUT)

    def get_name_value(self) -> str:
        return self.page.input_value(self.NAME_INPUT)

    def get_text_element_content(self) -> str:
        return self.page.text_content(self.TEXT_ELEMENT)

    def is_email_field_visible(self) -> bool:
        return self.page.is_visible(self.EMAIL_INPUT)

    def is_name_field_visible(self) -> bool:
        return self.page.is_visible(self.NAME_INPUT)

