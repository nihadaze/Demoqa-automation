"""
Reusable helper utilities used across UI and API tests.
"""
import os
import time
import allure
from datetime import datetime
from faker import Faker
from config import SCREENSHOTS_DIR

fake = Faker()


def take_screenshot(driver, name: str = "") -> str:
    """Take a screenshot and attach it to the Allure report."""
    os.makedirs(SCREENSHOTS_DIR, exist_ok=True)
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"{name}_{timestamp}.png" if name else f"screenshot_{timestamp}.png"
    filepath = os.path.join(SCREENSHOTS_DIR, filename)
    driver.save_screenshot(filepath)
    with open(filepath, "rb") as f:
        allure.attach(f.read(), name=name or "screenshot", attachment_type=allure.attachment_type.PNG)
    return filepath


def generate_user() -> dict:
    """Generate random user data for registration tests."""
    password = fake.password(length=12, special_chars=True, digits=True, upper_case=True)
    return {
        "userName": fake.user_name() + str(fake.random_int(100, 999)),
        "password": password,
        "firstName": fake.first_name(),
        "lastName": fake.last_name(),
        "email": fake.email(),
    }


def scroll_to_element(driver, element):
    """Scroll an element into view."""
    driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", element)
    time.sleep(0.3)


def remove_ads(driver):
    """Remove ad iframes and fixed banners that overlap clickable elements on DemoQA."""
    driver.execute_script("""
        const ads = document.querySelectorAll(
            '#fixedban, .ad-space, [id*="google_ads"], iframe[src*="ads"], .adsbygoogle'
        );
        ads.forEach(el => el.remove());
        document.querySelectorAll('iframe').forEach(f => {
            if (f.src && f.src.includes('ad')) f.remove();
        });
    """)
