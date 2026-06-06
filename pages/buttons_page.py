"""
Page Object for DemoQA Buttons page.
URL: https://demoqa.com/buttons
"""
import allure
from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains
from pages.base_page import BasePage
from config import URLS


class ButtonsPage(BasePage):

    DOUBLE_CLICK_BTN = (By.ID, "doubleClickBtn")
    RIGHT_CLICK_BTN  = (By.ID, "rightClickBtn")
    # "Click Me" is the third button - use exact text match
    CLICK_ME_BTN     = (By.XPATH, "//button[normalize-space()='Click Me']")
    DOUBLE_CLICK_MSG = (By.ID, "doubleClickMessage")
    RIGHT_CLICK_MSG  = (By.ID, "rightClickMessage")
    CLICK_ME_MSG     = (By.ID, "dynamicClickMessage")

    def open(self):
        super().open(URLS["buttons"])

    @allure.step("Double click")
    def double_click(self):
        el = self.find(self.DOUBLE_CLICK_BTN)
        self.js_scroll_to(self.DOUBLE_CLICK_BTN)
        ActionChains(self.driver).double_click(el).perform()

    @allure.step("Right click")
    def right_click(self):
        el = self.find(self.RIGHT_CLICK_BTN)
        self.js_scroll_to(self.RIGHT_CLICK_BTN)
        ActionChains(self.driver).context_click(el).perform()

    @allure.step("Click Me")
    def click_me(self):
        self.js_click(self.CLICK_ME_BTN)

    def get_double_click_message(self) -> str:
        return self.get_text(self.DOUBLE_CLICK_MSG)

    def get_right_click_message(self) -> str:
        return self.get_text(self.RIGHT_CLICK_MSG)

    def get_click_me_message(self) -> str:
        return self.get_text(self.CLICK_ME_MSG)

    def is_double_click_msg_visible(self) -> bool:
        return self.is_visible(self.DOUBLE_CLICK_MSG)

    def is_right_click_msg_visible(self) -> bool:
        return self.is_visible(self.RIGHT_CLICK_MSG)

    def is_click_me_msg_visible(self) -> bool:
        return self.is_visible(self.CLICK_ME_MSG)