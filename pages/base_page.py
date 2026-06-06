"""
BasePage — parent class for all Page Object Model pages.
Wraps common Selenium actions with explicit waits and error handling.
"""
import allure
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.keys import Keys
from selenium.common.exceptions import TimeoutException, NoSuchElementException
from config import EXPLICIT_WAIT
from utils.helpers import scroll_to_element, remove_ads


class BasePage:
    """All page objects inherit from this class."""

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, EXPLICIT_WAIT)
        self.actions = ActionChains(driver)

    # ── Navigation ────────────────────────────────────────────────────────────

    def open(self, url: str):
        with allure.step(f"Open URL: {url}"):
            self.driver.get(url)
            remove_ads(self.driver)

    def get_title(self) -> str:
        return self.driver.title

    def get_current_url(self) -> str:
        return self.driver.current_url

    def refresh(self):
        self.driver.refresh()
        remove_ads(self.driver)

    # ── Element interactions ──────────────────────────────────────────────────

    def find(self, locator):
        return self.wait.until(EC.presence_of_element_located(locator))

    def find_all(self, locator):
        return self.wait.until(EC.presence_of_all_elements_located(locator))

    def click(self, locator):
        with allure.step(f"Click element: {locator}"):
            element = self.wait.until(EC.element_to_be_clickable(locator))
            scroll_to_element(self.driver, element)
            try:
                element.click()
            except Exception:
                self.driver.execute_script("arguments[0].click();", element)

    def type(self, locator, text: str, clear: bool = True):
        with allure.step(f"Type '{text}' into {locator}"):
            element = self.wait.until(EC.visibility_of_element_located(locator))
            if clear:
                element.clear()
            element.send_keys(text)

    def get_text(self, locator) -> str:
        element = self.wait.until(EC.visibility_of_element_located(locator))
        return element.text.strip()

    def get_value(self, locator) -> str:
        element = self.wait.until(EC.visibility_of_element_located(locator))
        return element.get_attribute("value")

    def is_visible(self, locator, timeout: int = 5) -> bool:
        try:
            WebDriverWait(self.driver, timeout).until(
                EC.visibility_of_element_located(locator)
            )
            return True
        except TimeoutException:
            return False

    def is_enabled(self, locator) -> bool:
        return self.find(locator).is_enabled()

    def is_selected(self, locator) -> bool:
        return self.find(locator).is_selected()

    def get_attribute(self, locator, attribute: str) -> str:
        return self.find(locator).get_attribute(attribute)

    # ── Waits ─────────────────────────────────────────────────────────────────

    def wait_for_visible(self, locator, timeout: int = None):
        t = timeout or EXPLICIT_WAIT
        return WebDriverWait(self.driver, t).until(
            EC.visibility_of_element_located(locator)
        )

    def wait_for_text(self, locator, text: str):
        return self.wait.until(
            EC.text_to_be_present_in_element(locator, text)
        )

    def wait_for_url(self, url_part: str):
        return self.wait.until(EC.url_contains(url_part))

    # ── Alerts ────────────────────────────────────────────────────────────────

    def get_alert_text(self) -> str:
        alert = self.wait.until(EC.alert_is_present())
        return alert.text

    def accept_alert(self):
        with allure.step("Accept alert"):
            alert = self.wait.until(EC.alert_is_present())
            text = alert.text
            alert.accept()
            return text

    def dismiss_alert(self):
        with allure.step("Dismiss alert"):
            alert = self.wait.until(EC.alert_is_present())
            alert.dismiss()

    def type_in_alert(self, text: str):
        alert = self.wait.until(EC.alert_is_present())
        alert.send_keys(text)
        alert.accept()

    # ── Frames ────────────────────────────────────────────────────────────────

    def switch_to_frame(self, locator):
        self.wait.until(EC.frame_to_be_available_and_switch_to_it(locator))

    def switch_to_default(self):
        self.driver.switch_to.default_content()

    # ── JavaScript helpers ────────────────────────────────────────────────────

    def js_click(self, locator):
        element = self.find(locator)
        self.driver.execute_script("arguments[0].click();", element)

    def js_scroll_to(self, locator):
        element = self.find(locator)
        self.driver.execute_script("arguments[0].scrollIntoView({block:'center'});", element)

    def remove_ads(self):
        remove_ads(self.driver)
