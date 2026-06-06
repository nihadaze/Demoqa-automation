"""
Central configuration — loads from .env and exposes typed constants.
"""
import os
from dotenv import load_dotenv

load_dotenv()

BASE_URL         = os.getenv("BASE_URL", "https://demoqa.com")
API_BASE_URL     = os.getenv("API_BASE_URL", "https://demoqa.com")
BROWSER          = os.getenv("BROWSER", "chrome").lower()
HEADLESS         = os.getenv("HEADLESS", "true").lower() == "true"
IMPLICIT_WAIT    = int(os.getenv("IMPLICIT_WAIT", 10))
EXPLICIT_WAIT    = int(os.getenv("EXPLICIT_WAIT", 15))
SCREENSHOTS_DIR  = os.path.join(os.path.dirname(__file__), "screenshots")

# DemoQA section URLs
URLS = {
    "text_box":     f"{BASE_URL}/text-box",
    "check_box":    f"{BASE_URL}/checkbox",
    "radio_button": f"{BASE_URL}/radio-button",
    "web_tables":   f"{BASE_URL}/webtables",
    "buttons":      f"{BASE_URL}/buttons",
    "alerts":       f"{BASE_URL}/alerts",
    "frames":       f"{BASE_URL}/frames",
    "date_picker":  f"{BASE_URL}/date-picker",
    "book_store":   f"{BASE_URL}/books",
    "login":        f"{BASE_URL}/login",
    "profile":      f"{BASE_URL}/profile",
}

# API endpoints
API = {
    "register":     f"{API_BASE_URL}/Account/v1/User",
    "login":        f"{API_BASE_URL}/Account/v1/GenerateToken",
    "user":         f"{API_BASE_URL}/Account/v1/User",
    "authorized":   f"{API_BASE_URL}/Account/v1/Authorized",
    "books":        f"{API_BASE_URL}/BookStore/v1/Books",
    "book":         f"{API_BASE_URL}/BookStore/v1/Book",
    "favorites":    f"{API_BASE_URL}/BookStore/v1/Books",
}
