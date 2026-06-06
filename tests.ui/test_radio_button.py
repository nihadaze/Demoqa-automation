"""
UI Tests — Radio Button
"""
import allure
import pytest
from pages.radio_button_page import RadioButtonPage


@allure.feature("Elements")
@allure.story("Radio Button")
@pytest.mark.ui
class TestRadioButton:

    @allure.title("Click Yes and verify output shows Yes")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_click_yes_radio(self, driver):
        page = RadioButtonPage(driver)
        page.open()
        page.click_yes()
        assert page.get_selected_text() == "Yes"

    @allure.title("Click Impressive and verify output shows Impressive")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_click_impressive_radio(self, driver):
        page = RadioButtonPage(driver)
        page.open()
        page.click_impressive()
        assert page.get_selected_text() == "Impressive"

    @allure.title("Yes radio is checked after clicking")
    @allure.severity(allure.severity_level.NORMAL)
    def test_yes_radio_is_selected(self, driver):
        page = RadioButtonPage(driver)
        page.open()
        page.click_yes()
        assert page.is_yes_selected()

    @allure.title("Impressive radio is checked after clicking")
    @allure.severity(allure.severity_level.NORMAL)
    def test_impressive_radio_is_selected(self, driver):
        page = RadioButtonPage(driver)
        page.open()
        page.click_impressive()
        assert page.is_impressive_selected()

    @allure.title("No radio button is disabled")
    @allure.severity(allure.severity_level.NORMAL)
    def test_no_radio_is_disabled(self, driver):
        page = RadioButtonPage(driver)
        page.open()
        assert not page.is_no_enabled()

    @allure.title("Selecting Yes deselects Impressive")
    @allure.severity(allure.severity_level.NORMAL)
    def test_yes_deselects_impressive(self, driver):
        page = RadioButtonPage(driver)
        page.open()
        page.click_impressive()
        page.click_yes()
        assert page.is_yes_selected()
        assert not page.is_impressive_selected()