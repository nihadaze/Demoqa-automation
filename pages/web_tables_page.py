"""
Page Object for DemoQA Web Tables page.
URL: https://demoqa.com/webtables
"""
import allure
from selenium.webdriver.common.by import By
from pages.base_page import BasePage
from config import URLS


class WebTablesPage(BasePage):

    ADD_BUTTON     = (By.ID, "addNewRecordButton")
    SEARCH_BOX     = (By.ID, "searchBox")
    TABLE_ROWS     = (By.CSS_SELECTOR, ".rt-tr-group")
    TABLE_CELLS    = (By.CSS_SELECTOR, ".rt-td")
    FIRST_NAME     = (By.ID, "firstName")
    LAST_NAME      = (By.ID, "lastName")
    EMAIL          = (By.ID, "userEmail")
    AGE            = (By.ID, "age")
    SALARY         = (By.ID, "salary")
    DEPARTMENT     = (By.ID, "department")
    SUBMIT         = (By.ID, "submit")
    EDIT_BUTTONS   = (By.CSS_SELECTOR, "span[title='Edit']")
    DELETE_BUTTONS = (By.CSS_SELECTOR, "span[title='Delete']")
    NO_ROWS_FOUND  = (By.CSS_SELECTOR, ".rt-noData")

    def open(self):
        super().open(URLS["web_tables"])

    @allure.step("Click Add button")
    def click_add(self):
        self.click(self.ADD_BUTTON)

    @allure.step("Fill registration form")
    def fill_form(self, first, last, email, age, salary, department):
        self.type(self.FIRST_NAME, first)
        self.type(self.LAST_NAME, last)
        self.type(self.EMAIL, email)
        self.type(self.AGE, age)
        self.type(self.SALARY, salary)
        self.type(self.DEPARTMENT, department)

    @allure.step("Submit form")
    def submit_form(self):
        self.click(self.SUBMIT)

    def add_record(self, first, last, email, age, salary, department):
        self.click_add()
        self.fill_form(first, last, email, age, salary, department)
        self.submit_form()

    @allure.step("Search: {keyword}")
    def search(self, keyword: str):
        self.type(self.SEARCH_BOX, keyword)

    @allure.step("Delete first record")
    def delete_first_record(self):
        btns = self.find_all(self.DELETE_BUTTONS)
        if btns:
            self.driver.execute_script("arguments[0].click();", btns[0])

    @allure.step("Edit first record")
    def edit_first_record(self):
        btns = self.find_all(self.EDIT_BUTTONS)
        if btns:
            self.driver.execute_script("arguments[0].click();", btns[0])

    def get_table_data(self) -> list:
        rows = self.find_all(self.TABLE_ROWS)
        return [r.text.strip() for r in rows if r.text.strip()]

    def is_record_in_table(self, keyword: str) -> bool:
        data = self.get_table_data()
        return any(keyword.lower() in row.lower() for row in data)

    def is_no_data_shown(self) -> bool:
        return self.is_visible(self.NO_ROWS_FOUND, timeout=5)