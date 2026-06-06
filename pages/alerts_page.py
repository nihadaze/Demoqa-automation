"""
Page Object for DemoQA Alerts page.
URL: https://demoqa.com/alerts
"""
import allure
from selenium.webdriver.common.by import By
from pages.base_page import BasePage
from config import URLS


class AlertsPage(BasePage):

    # ── Locators ──────────────────────────────────────────────────────────────
    ALERT_BTN         = (By.ID, "alertButton")
    TIMER_ALERT_BTN   = (By.ID, "timerAlertButton")
    CONFIRM_BTN       = (By.ID, "confirmButton")
    PROMPT_BTN        = (By.ID, "promtButton")

    CONFIRM_RESULT    = (By.ID, "confirmResult")
    PROMPT_RESULT     = (By.ID, "promptResult")

    # ── Actions ───────────────────────────────────────────────────────────────

    def open(self):
        super().open(URLS["alerts"])

    @allure.step("Click Alert button")
    def click_alert_button(self):
        self.click(self.ALERT_BTN)

    @allure.step("Click Timer Alert button")
    def click_timer_alert(self):
        self.click(self.TIMER_ALERT_BTN)

    @allure.step("Click Confirm button")
    def click_confirm_button(self):
        self.click(self.CONFIRM_BTN)

    @allure.step("Click Prompt button")
    def click_prompt_button(self):
        self.click(self.PROMPT_BTN)

    @allure.step("Accept alert")
    def accept_alert(self) -> str:
        return super().accept_alert()

    @allure.step("Dismiss alert")
    def dismiss_alert(self):
        super().dismiss_alert()

    @allure.step("Type in prompt: {text}")
    def type_in_prompt(self, text: str):
        super().type_in_alert(text)

    def get_confirm_result(self) -> str:
        return self.get_text(self.CONFIRM_RESULT)

    def get_prompt_result(self) -> str:
        return self.get_text(self.PROMPT_RESULT)