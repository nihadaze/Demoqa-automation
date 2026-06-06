"""
Page Object for DemoQA Radio Button page.
URL: https://demoqa.com/radio-button
"""
import allure
from selenium.webdriver.common.by import By
from pages.base_page import BasePage
from config import URLS


class RadioButtonPage(BasePage):

    YES_RADIO        = (By.CSS_SELECTOR, "label[for='yesRadio']")
    IMPRESSIVE_RADIO = (By.CSS_SELECTOR, "label[for='impressiveRadio']")
    NO_RADIO         = (By.CSS_SELECTOR, "label[for='noRadio']")
    YES_INPUT        = (By.ID, "yesRadio")
    IMPRESSIVE_INPUT = (By.ID, "impressiveRadio")
    NO_INPUT         = (By.ID, "noRadio")
    # Output: "You have selected Yes" inside a <p> with <span class="text-success">
    OUTPUT_SUCCESS   = (By.CSS_SELECTOR, "p .text-success")

    def open(self):
        super().open(URLS["radio_button"])

    @allure.step("Click Yes")
    def click_yes(self):
        self.click(self.YES_RADIO)

    @allure.step("Click Impressive")
    def click_impressive(self):
        self.click(self.IMPRESSIVE_RADIO)

    @allure.step("Click No")
    def click_no(self):
        self.click(self.NO_RADIO)

    def get_selected_text(self) -> str:
        """Returns the selected value text e.g. 'Yes' or 'Impressive'."""
        return self.get_text(self.OUTPUT_SUCCESS)

    def is_yes_selected(self) -> bool:
        return self.driver.execute_script(
            "return document.getElementById('yesRadio').checked"
        )

    def is_impressive_selected(self) -> bool:
        return self.driver.execute_script(
            "return document.getElementById('impressiveRadio').checked"
        )

    def is_no_enabled(self) -> bool:
        return self.find(self.NO_INPUT).is_enabled()