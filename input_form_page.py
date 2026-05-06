"""Input Form Submit page (Scenario 3).

Locator strategies used: ID, NAME, CSS_SELECTOR, XPATH.
"""
from selenium.webdriver.common.by import By

from framework.base import BasePage


class InputFormPage(BasePage):
    # The page renders the global "Contact Sales" form three times in addition
    # to the playground form, so we anchor everything within the playground
    # form (CSS selectors here use only ids unique to that form).
    NAME = (By.ID, "name")
    EMAIL = (By.ID, "inputEmail4")
    PASSWORD = (By.ID, "inputPassword4")
    COMPANY = (By.ID, "company")
    WEBSITE = (By.ID, "websitename")
    COUNTRY = (By.NAME, "country")  # the only <select name='country'> on the page
    CITY = (By.ID, "inputCity")
    ADDRESS_1 = (By.ID, "inputAddress1")
    ADDRESS_2 = (By.ID, "inputAddress2")
    STATE = (By.ID, "inputState")  # has no name attribute
    ZIP = (By.ID, "inputZip")

    SUBMIT_BTN = (By.CSS_SELECTOR, "button.selenium_btn[type='submit']")
    SUCCESS_MSG = (
        By.XPATH,
        "//*[contains(normalize-space(.), 'Thanks for contacting us')]",
    )

    def click_submit(self) -> None:
        self.click(self.SUBMIT_BTN)

    def name_validation_message(self) -> str:
        return self.validation_message(self.NAME)

    def fill_form(
        self,
        *,
        name: str,
        email: str,
        password: str = "Pass@1234",
        company: str = "TestMu",
        website: str = "https://example.com",
        country: str = "United States",
        city: str = "New York",
        address_1: str = "1 Main St",
        address_2: str = "Apt 1",
        state: str = "NY",
        zip_code: str = "10001",
    ) -> None:
        self.type(self.NAME, name)
        self.type(self.EMAIL, email)
        self.type(self.PASSWORD, password)
        self.type(self.COMPANY, company)
        self.type(self.WEBSITE, website)
        # Country select uses visible text per requirement
        self.select_by_visible_text(self.COUNTRY, country)
        self.type(self.CITY, city)
        self.type(self.ADDRESS_1, address_1)
        self.type(self.ADDRESS_2, address_2)
        self.type(self.STATE, state)
        self.type(self.ZIP, zip_code)

    def success_message(self) -> str:
        return self.text_of(self.SUCCESS_MSG)
