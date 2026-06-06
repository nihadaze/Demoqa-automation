"""
UI Tests — Alerts page
URL: https://demoqa.com/alerts
"""
import allure
import pytest
from pages.alerts_page import AlertsPage


@allure.feature("Alerts, Frame & Windows")
@allure.story("Alerts")
@pytest.mark.ui
class TestAlerts:

    @allure.title("Simple alert shows correct text")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_simple_alert_text(self, driver):
        page = AlertsPage(driver)
        page.open()
        page.click_alert_button()
        text = page.accept_alert()
        assert "You clicked a button" in text, f"Unexpected alert text: {text}"

    @allure.title("Simple alert can be accepted")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_simple_alert_accept(self, driver):
        page = AlertsPage(driver)
        page.open()
        page.click_alert_button()
        page.accept_alert()
        # If no exception is raised, alert was accepted successfully
        assert True

    @allure.title("Confirm alert — click OK shows Ok result")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_confirm_alert_ok(self, driver):
        page = AlertsPage(driver)
        page.open()
        page.click_confirm_button()
        page.accept_alert()
        assert "Ok" in page.get_confirm_result(), "Result should show Ok"

    @allure.title("Confirm alert — click Cancel shows Cancel result")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_confirm_alert_cancel(self, driver):
        page = AlertsPage(driver)
        page.open()
        page.click_confirm_button()
        page.dismiss_alert()
        assert "Cancel" in page.get_confirm_result(), "Result should show Cancel"

    @allure.title("Prompt alert — type text and verify output")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_prompt_alert_with_text(self, driver):
        page = AlertsPage(driver)
        page.open()
        page.click_prompt_button()
        page.type_in_prompt("Hello DemoQA")
        assert "Hello DemoQA" in page.get_prompt_result(), \
            "Prompt result should contain typed text"

    @allure.title("Timer alert appears after delay")
    @allure.severity(allure.severity_level.NORMAL)
    def test_timer_alert_appears(self, driver):
        import time
        page = AlertsPage(driver)
        page.open()
        page.click_timer_alert()
        time.sleep(6)  # timer alert appears after 5 seconds
        text = page.accept_alert()
        assert "This alert appeared after 5 seconds" in text, \
            f"Unexpected timer alert text: {text}"