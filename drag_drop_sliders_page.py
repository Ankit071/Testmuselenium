"""Drag & Drop Sliders page (Scenario 2).

The ``Default value 15`` slider on the playground is the third slider whose
output is ``<output id="rangeSuccess">15</output>`` and whose handle is the
``<input type="range">`` immediately before it.

Locator strategies: ID (output), XPATH (sibling), CSS_SELECTOR (range input).
"""
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys

from framework.base import BasePage


class DragDropSlidersPage(BasePage):
    SLIDER_15_OUTPUT = (By.ID, "rangeSuccess")
    SLIDER_15_HANDLE = (
        By.XPATH,
        "//output[@id='rangeSuccess']/preceding-sibling::input[@type='range'][1]",
    )

    def get_value(self) -> int:
        # Use text_of so a stale DOM (from ongoing hydration) is retried.
        return int(self.text_of(self.SLIDER_15_OUTPUT))

    def _resolve_handle(self):
        # Re-resolve every time to dodge React re-renders/hydration.
        return self.driver.find_element(*self.SLIDER_15_HANDLE)

    def set_value(self, target: int) -> None:
        """Drag the handle approximately, then arrow-key to exact target."""
        # Wait for the output to settle before touching anything.
        self.get_value()

        handle = self._resolve_handle()
        self._scroll_into_view(handle)

        # Approximate drag for "real" interaction (per the test scenario).
        try:
            current = self.get_value()
            handle = self._resolve_handle()
            width = handle.size["width"] or 200
            pixels_per_unit = max(width / 100.0, 1.0)
            offset = int((target - current) * pixels_per_unit)
            (
                ActionChains(self.driver)
                .click_and_hold(handle)
                .move_by_offset(offset, 0)
                .release()
                .perform()
            )
        except Exception:
            # Some Chrome builds reject huge offsets; fall back to keys only.
            try:
                self._resolve_handle().click()
            except Exception:
                pass

        # Fine-tune via keyboard arrow keys (works for input[type=range]).
        for _ in range(200):
            current = self.get_value()
            if current == target:
                break
            handle = self._resolve_handle()
            handle.send_keys(Keys.ARROW_RIGHT if current < target else Keys.ARROW_LEFT)
