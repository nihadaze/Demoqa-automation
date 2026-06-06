"""
UI Tests — Web Tables page
URL: https://demoqa.com/webtables
"""
import allure
import pytest
from pages.web_tables_page import WebTablesPage


@allure.feature("Elements")
@allure.story("Web Tables")
@pytest.mark.ui
class TestWebTables:

    # ── Test data ─────────────────────────────────────────────────────────────
    NEW_RECORD = {
        "first": "Nihad",
        "last": "Mammadov",
        "email": "nihad@test.com",
        "age": "28",
        "salary": "5000",
        "department": "QA",
    }

    @allure.title("Default table has 3 records")
    @allure.severity(allure.severity_level.NORMAL)
    def test_default_table_has_records(self, driver):
        page = WebTablesPage(driver)
        page.open()
        rows = page.get_table_data()
        assert len(rows) >= 3, "Table should have at least 3 default records"

    @allure.title("Add a new record to the table")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_add_new_record(self, driver):
        page = WebTablesPage(driver)
        page.open()
        page.add_record(**self.NEW_RECORD)
        assert page.is_record_in_table("Nihad"), "New record should appear in the table"

    @allure.title("Search for existing record")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_search_existing_record(self, driver):
        page = WebTablesPage(driver)
        page.open()
        page.search("Cierra")
        assert page.is_record_in_table("Cierra"), "Cierra should appear in search results"

    @allure.title("Search for non-existing record shows no data")
    @allure.severity(allure.severity_level.NORMAL)
    def test_search_nonexistent_record(self, driver):
        page = WebTablesPage(driver)
        page.open()
        page.search("noexist")
        assert page.is_no_data_shown(), "No data message should appear for invalid search"

    @allure.title("Delete a record from the table")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_delete_record(self, driver):
        page = WebTablesPage(driver)
        page.open()
        page.search("Kierra")
        rows_before = page.get_table_data()
        page.delete_first_record()
        page.search("Kierra")
        assert page.is_no_data_shown(), "Deleted record should no longer appear"

    @allure.title("Edit an existing record")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_edit_record(self, driver):
        page = WebTablesPage(driver)
        page.open()
        page.edit_first_record()
        page.type(page.FIRST_NAME, "UpdatedName")
        page.submit_form()
        assert page.is_record_in_table("UpdatedName"), "Edited name should appear in table"

    @allure.title("Add multiple records to the table")
    @allure.severity(allure.severity_level.NORMAL)
    def test_add_multiple_records(self, driver):
        page = WebTablesPage(driver)
        page.open()
        for i in range(3):
            page.add_record(
                first=f"User{i}",
                last=f"Last{i}",
                email=f"user{i}@test.com",
                age="25",
                salary="3000",
                department="Dev",
            )
        assert page.is_record_in_table("User0"), "First added record should be in table"
        assert page.is_record_in_table("User2"), "Third added record should be in table"