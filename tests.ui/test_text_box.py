"""
UI Tests — Text Box
"""
import allure
import pytest
from pages.text_box_page import TextBoxPage
from utils.helpers import generate_user


@allure.feature("Elements")
@allure.story("Text Box")
@pytest.mark.ui
class TestTextBox:

    @allure.title("Submit all fields and verify output is displayed")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_fill_all_fields(self, driver):
        page = TextBoxPage(driver)
        page.open()
        page.fill_and_submit("John Doe", "john@example.com", "123 Main St", "456 Oak Ave")
        assert page.is_output_displayed()

    @allure.title("Output name matches input")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_output_name_matches_input(self, driver):
        page = TextBoxPage(driver)
        page.open()
        page.fill_and_submit("Jane Smith", "jane@example.com", "Street A", "Street B")
        assert "Jane Smith" in page.get_output_name()

    @allure.title("Output email matches input")
    @allure.severity(allure.severity_level.NORMAL)
    def test_output_email_matches_input(self, driver):
        page = TextBoxPage(driver)
        page.open()
        page.fill_and_submit("Test User", "testuser@mail.com", "Street A", "Street B")
        assert "testuser@mail.com" in page.get_output_email()

    @allure.title("Output current address matches input")
    @allure.severity(allure.severity_level.NORMAL)
    def test_output_current_address_matches_input(self, driver):
        page = TextBoxPage(driver)
        page.open()
        page.fill_and_submit("Test User", "test@mail.com", "100 Current Ave", "200 Permanent Blvd")
        assert "100 Current Ave" in page.get_output_current_address()

    @allure.title("Output permanent address matches input")
    @allure.severity(allure.severity_level.NORMAL)
    def test_output_permanent_address_matches_input(self, driver):
        page = TextBoxPage(driver)
        page.open()
        page.fill_and_submit("Test User", "test@mail.com", "100 Current Ave", "200 Permanent Blvd")
        assert "200 Permanent Blvd" in page.get_output_permanent_address()

    @allure.title("Submit with random user data")
    @allure.severity(allure.severity_level.NORMAL)
    def test_submit_with_random_data(self, driver):
        user = generate_user()
        page = TextBoxPage(driver)
        page.open()
        page.fill_and_submit(
            user["firstName"] + " " + user["lastName"],
            user["email"], "Random St 123", "Random Ave 456"
        )
        assert page.is_output_displayed()

    @allure.title("Submit with only name")
    @allure.severity(allure.severity_level.MINOR)
    def test_submit_with_only_name(self, driver):
        page = TextBoxPage(driver)
        page.open()
        page.fill_full_name("Only Name")
        page.click_submit()
        assert page.is_output_displayed()