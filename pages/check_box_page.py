"""
Page Object for DemoQA Check Box page.
URL: https://demoqa.com/checkbox
"""
import allure
from selenium.webdriver.common.by import By
from pages.base_page import BasePage
from config import URLS


class CheckBoxPage(BasePage):

    EXPAND_ALL         = (By.CSS_SELECTOR, "button[title='Expand all']")
    COLLAPSE_ALL       = (By.CSS_SELECTOR, "button[title='Collapse all']")
    HOME_CHECKBOX      = (By.CSS_SELECTOR, "label[for='tree-node-home'] span.rct-checkbox")
    DESKTOP_CHECKBOX   = (By.CSS_SELECTOR, "label[for='tree-node-desktop'] span.rct-checkbox")
    DOCUMENTS_CHECKBOX = (By.CSS_SELECTOR, "label[for='tree-node-documents'] span.rct-checkbox")
    DOWNLOADS_CHECKBOX = (By.CSS_SELECTOR, "label[for='tree-node-downloads'] span.rct-checkbox")
    SELECTED_ITEMS     = (By.CSS_SELECTOR, "span.text-success")
    OUTPUT_BOX         = (By.CSS_SELECTOR, ".check-box-tree-wrapper")
    ALL_CHECKBOXES     = (By.CSS_SELECTOR, "span.rct-checkbox")

    def open(self):
        super().open(URLS["check_box"])

    @allure.step("Expand all")
    def expand_all(self):
        self.click(self.EXPAND_ALL)

    @allure.step("Collapse all")
    def collapse_all(self):
        self.click(self.COLLAPSE_ALL)

    @allure.step("Select Home checkbox")
    def select_home(self):
        self.click(self.HOME_CHECKBOX)

    @allure.step("Select Desktop checkbox")
    def select_desktop(self):
        self.expand_all()
        self.click(self.DESKTOP_CHECKBOX)

    @allure.step("Select Documents checkbox")
    def select_documents(self):
        self.expand_all()
        self.click(self.DOCUMENTS_CHECKBOX)

    @allure.step("Select Downloads checkbox")
    def select_downloads(self):
        self.expand_all()
        self.click(self.DOWNLOADS_CHECKBOX)

    def get_selected_items(self) -> list:
        items = self.find_all(self.SELECTED_ITEMS)
        return [item.text.strip().lower() for item in items]

    def is_output_displayed(self) -> bool:
        return self.is_visible(self.OUTPUT_BOX)

    def get_checkbox_count(self) -> int:
        self.expand_all()
        return len(self.find_all(self.ALL_CHECKBOXES))