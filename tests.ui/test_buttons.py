"""
UI Tests — Buttons
"""
import allure
import pytest
from pages.buttons_page import ButtonsPage


@allure.feature("Elements")
@allure.story("Buttons")
@pytest.mark.ui
class TestButtons:

    @allure.title("Double click shows correct message")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_double_click(self, driver):
        page = ButtonsPage(driver)
        page.open()
        page.double_click()
        assert page.is_double_click_msg_visible()
        assert page.get_double_click_message() == "You have done a double click"

    @allure.title("Right click shows correct message")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_right_click(self, driver):
        page = ButtonsPage(driver)
        page.open()
        page.right_click()
        assert page.is_right_click_msg_visible()
        assert page.get_right_click_message() == "You have done a right click"

    @allure.title("Single click shows correct message")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_single_click(self, driver):
        page = ButtonsPage(driver)
        page.open()
        page.click_me()
        assert page.is_click_me_msg_visible()
        assert page.get_click_me_message() == "You have done a dynamic click"

    @allure.title("All three buttons work in sequence")
    @allure.severity(allure.severity_level.NORMAL)
    def test_all_buttons_in_sequence(self, driver):
        page = ButtonsPage(driver)
        page.open()
        page.double_click()
        page.right_click()
        page.click_me()
        assert page.is_double_click_msg_visible()
        assert page.is_right_click_msg_visible()
        assert page.is_click_me_msg_visible()