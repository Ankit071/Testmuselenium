"""Simple Form Demo page (Scenario 1).

Locator strategies used: CSS_SELECTOR (tag-qualified to disambiguate the
duplicate ``user-message`` id present on the page), ID, XPATH.
"""
from selenium.webdriver.common.by import By

from framework.base import BasePage


class SimpleFormPage(BasePage):
    # The page has TWO elements with id="user-message" (an <input> and a
    # wrapping <div>), so we tag-qualify the input via CSS.
    MESSAGE_INPUT = (By.CSS_SELECTOR, "input#user-message")
    SHOW_MESSAGE_BTN = (By.ID, "showInput")
    DISPLAYED_MESSAGE = (By.XPATH, "//p[@id='message']")

    def enter_message(self, message: str) -> None:
        self.type(self.MESSAGE_INPUT, message)

    def click_get_checked_value(self) -> None:
        # Use a JS-driven click here: the page is rendered with Next.js and the
        # native click occasionally lands before the React handler is wired up
        # (or is intercepted by a sticky banner). JS click directly invokes
        # the bound onclick handler.
        self.js_click(self.SHOW_MESSAGE_BTN)

    def get_displayed_message(self) -> str:
        return self.text_of(self.DISPLAYED_MESSAGE)
