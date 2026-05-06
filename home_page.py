"""Selenium Playground landing page."""
from selenium.webdriver.common.by import By

from framework.base import BasePage
from framework.config import config


class HomePage(BasePage):
    URL = config.get("base_url")

    SIMPLE_FORM_DEMO = (By.LINK_TEXT, "Simple Form Demo")
    DRAG_DROP_SLIDERS = (By.LINK_TEXT, "Drag & Drop Sliders")
    INPUT_FORM_SUBMIT = (By.LINK_TEXT, "Input Form Submit")

    def load(self) -> None:
        self.open(self.URL)

    def go_to_simple_form_demo(self) -> None:
        self.click(self.SIMPLE_FORM_DEMO)
        self.wait_for_url_contains("simple-form-demo")
        self.wait_for_ready()

    def go_to_drag_drop_sliders(self) -> None:
        self.click(self.DRAG_DROP_SLIDERS)
        self.wait_for_url_contains("drag-drop-range-sliders-demo")
        self.wait_for_ready()

    def go_to_input_form_submit(self) -> None:
        self.click(self.INPUT_FORM_SUBMIT)
        self.wait_for_url_contains("input-form-demo")
        self.wait_for_ready()
