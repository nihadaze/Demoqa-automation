"""
Page Object for DemoQA Text Box page.
URL: https://demoqa.com/text-box
"""
import allure
from selenium.webdriver.common.by import By
from pages.base_page import BasePage
from config import URLS


class TextBoxPage(BasePage):

    FULL_NAME         = (By.ID, "userName")
    EMAIL             = (By.ID, "userEmail")
    CURRENT_ADDRESS   = (By.ID, "currentAddress")
    PERMANENT_ADDRESS = (By.ID, "permanentAddress")
    SUBMIT_BUTTON     = (By.ID, "submit")
    OUTPUT_BOX        = (By.ID, "output")
    OUTPUT_NAME       = (By.CSS_SELECTOR, "#output #name")
    OUTPUT_EMAIL      = (By.CSS_SELECTOR, "#output #email")
    OUTPUT_CURRENT    = (By.CSS_SELECTOR, "#output #currentAddress")
    OUTPUT_PERMANENT  = (By.CSS_SELECTOR, "#output #permanentAddress")

    def open(self):
        super().open(URLS["text_box"])

    @allure.step("Fill full name: {name}")
    def fill_full_name(self, name: str):
        self.type(self.FULL_NAME, name)

    @allure.step("Fill email: {email}")
    def fill_email(self, email: str):
        self.type(self.EMAIL, email)

    @allure.step("Fill current address")
    def fill_current_address(self, address: str):
        self.type(self.CURRENT_ADDRESS, address)

    @allure.step("Fill permanent address")
    def fill_permanent_address(self, address: str):
        self.type(self.PERMANENT_ADDRESS, address)

    @allure.step("Click Submit")
    def click_submit(self):
        self.js_click(self.SUBMIT_BUTTON)

    def fill_and_submit(self, name, email, current, permanent):
        self.fill_full_name(name)
        self.fill_email(email)
        self.fill_current_address(current)
        self.fill_permanent_address(permanent)
        self.click_submit()

    def get_output_name(self) -> str:
        raw = self.get_text(self.OUTPUT_NAME)
        # Format: "Name:John Doe"
        return raw.split(":", 1)[-1].strip()

    def get_output_email(self) -> str:
        raw = self.get_text(self.OUTPUT_EMAIL)
        return raw.split(":", 1)[-1].strip()

    def get_output_current_address(self) -> str:
        raw = self.get_text(self.OUTPUT_CURRENT)
        return raw.split(":", 1)[-1].strip()

    def get_output_permanent_address(self) -> str:
        raw = self.get_text(self.OUTPUT_PERMANENT)
        return raw.split(":", 1)[-1].strip()

    def is_output_displayed(self) -> bool:
        return self.is_visible(self.OUTPUT_BOX)