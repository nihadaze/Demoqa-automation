"""
Root conftest.py — shared fixtures for UI and API tests.
"""
import pytest
import allure
import requests
from utils.driver_factory import get_driver
from utils.helpers import take_screenshot, generate_user
from config import API


# ── UI Fixtures ───────────────────────────────────────────────────────────────

@pytest.fixture(scope="function")
def driver():
    """
    Provide a fresh WebDriver for each test.
    Takes a screenshot and quits the browser after each test.
    """
    drv = get_driver()
    yield drv
    drv.quit()


@pytest.fixture(scope="function", autouse=True)
def screenshot_on_failure(request, driver=None):
    """
    Automatically take a screenshot when a UI test fails
    and attach it to the Allure report.
    """
    yield
    # Only runs for UI tests that have a driver fixture
    if request.node.rep_call.failed if hasattr(request.node, "rep_call") else False:
        if driver:
            take_screenshot(driver, f"FAILED_{request.node.name}")


@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """Make test result available to fixtures via request.node.rep_call."""
    outcome = yield
    rep = outcome.get_result()
    setattr(item, f"rep_{rep.when}", rep)


# ── API Fixtures ──────────────────────────────────────────────────────────────

@pytest.fixture(scope="session")
def api_session():
    """Provide a requests Session for API tests."""
    session = requests.Session()
    session.headers.update({"Content-Type": "application/json"})
    yield session
    session.close()


@pytest.fixture(scope="session")
def registered_user(api_session):
    """
    Register a new user once per session and return credentials.
    Used by API tests that need an authenticated user.
    """
    user = generate_user()
    response = api_session.post(API["register"], json={
        "userName": user["userName"],
        "password": user["password"],
    })
    # 201 = created, 406 = already exists (both are OK for test setup)
    assert response.status_code in [201, 406], (
        f"Failed to register user: {response.status_code} {response.text}"
    )
    return user


@pytest.fixture(scope="session")
def auth_token(api_session, registered_user):
    """
    Generate an auth token for the registered user.
    Returns the token string.
    """
    response = api_session.post(API["login"], json={
        "userName": registered_user["userName"],
        "password": registered_user["password"],
    })
    assert response.status_code == 200, (
        f"Login failed: {response.status_code} {response.text}"
    )
    token = response.json().get("token")
    assert token, "No token returned from login"
    return token


@pytest.fixture(scope="session")
def auth_headers(auth_token):
    """Return authorization headers dict."""
    return {"Authorization": f"Bearer {auth_token}"}


# ── Allure environment info ───────────────────────────────────────────────────

def pytest_configure(config):
    """Write Allure environment properties."""
    import os
    results_dir = "reports/allure-results"
    os.makedirs(results_dir, exist_ok=True)
    with open(os.path.join(results_dir, "environment.properties"), "w") as f:
        f.write("Project=DemoQA Automation\n")
        f.write("Base_URL=https://demoqa.com\n")
        f.write("Browser=Chrome\n")
        f.write("Framework=Pytest + Selenium\n")
