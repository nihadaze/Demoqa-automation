import os
from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from config import HEADLESS, IMPLICIT_WAIT, SCREENSHOTS_DIR


def get_driver() -> webdriver.Chrome:
    os.makedirs(SCREENSHOTS_DIR, exist_ok=True)
    options = webdriver.ChromeOptions()
    if HEADLESS:
        options.add_argument("--headless=new")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--disable-gpu")
    options.add_argument("--window-size=1920,1080")
    options.add_experimental_option("excludeSwitches", ["enable-logging"])

    # Let Selenium find ChromeDriver automatically from PATH
    driver = webdriver.Chrome(options=options)
    driver.implicitly_wait(IMPLICIT_WAIT)
    driver.maximize_window()
    return driver