"""
API Tests — Account API
Endpoints: /Account/v1/User, /Account/v1/GenerateToken, /Account/v1/Authorized
"""
import allure
import pytest
import requests
from utils.helpers import generate_user
from config import API


@allure.feature("BookStore API")
@allure.story("Account")
@pytest.mark.api
class TestAccountAPI:

    @allure.title("Register a new user — 201 Created")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_register_new_user(self, api_session):
        user = generate_user()
        response = api_session.post(API["register"], json={
            "userName": user["userName"],
            "password": user["password"],
        })
        assert response.status_code == 201, (
            f"Expected 201, got {response.status_code}. Body: {response.text}"
        )
        body = response.json()
        assert body["username"] == user["userName"]
        assert "userID" in body
        assert body["userID"] != ""

    @allure.title("Register with missing password — 400 Bad Request")
    @allure.severity(allure.severity_level.NORMAL)
    def test_register_missing_password(self, api_session):
        response = api_session.post(API["register"], json={
            "userName": "someuser123",
        })
        assert response.status_code == 400, (
            f"Expected 400, got {response.status_code}"
        )

    @allure.title("Register with weak password — 400 Bad Request")
    @allure.severity(allure.severity_level.NORMAL)
    def test_register_weak_password(self, api_session):
        response = api_session.post(API["register"], json={
            "userName": generate_user()["userName"],
            "password": "weakpass",
        })
        assert response.status_code == 400
        body = response.json()
        assert "message" in body

    @allure.title("Generate token for valid user — 200 OK")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_generate_token_valid_user(self, api_session, registered_user):
        response = api_session.post(API["login"], json={
            "userName": registered_user["userName"],
            "password": registered_user["password"],
        })
        assert response.status_code == 200
        body = response.json()
        assert "token" in body
        assert body["token"] is not None
        assert body["status"] == "Success"
        assert body["result"] == "User authorized successfully."

    @allure.title("Generate token with wrong password — 200 but no token")
    @allure.severity(allure.severity_level.NORMAL)
    def test_generate_token_wrong_password(self, api_session, registered_user):
        response = api_session.post(API["login"], json={
            "userName": registered_user["userName"],
            "password": "WrongPassword999!",
        })
        assert response.status_code == 200
        body = response.json()
        assert body["token"] is None
        assert body["status"] == "Failed"

    @allure.title("Generate token with missing fields — 400 Bad Request")
    @allure.severity(allure.severity_level.NORMAL)
    def test_generate_token_missing_fields(self, api_session):
        response = api_session.post(API["login"], json={})
        assert response.status_code == 400

    @allure.title("Authorized endpoint returns True for valid user")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_authorized_valid_user(self, api_session, registered_user):
        response = api_session.post(API["authorized"], json={
            "userName": registered_user["userName"],
            "password": registered_user["password"],
        })
        assert response.status_code == 200
        assert response.json() is True

    @allure.title("Authorized endpoint returns False for wrong password")
    @allure.severity(allure.severity_level.NORMAL)
    def test_authorized_wrong_password(self, api_session, registered_user):
        response = api_session.post(API["authorized"], json={
            "userName": registered_user["userName"],
            "password": "WrongPassword999!",
        })
        assert response.status_code == 200
        assert response.json() is False

    @allure.title("Response has correct Content-Type header")
    @allure.severity(allure.severity_level.MINOR)
    def test_response_content_type(self, api_session, registered_user):
        response = api_session.post(API["login"], json={
            "userName": registered_user["userName"],
            "password": registered_user["password"],
        })
        assert "application/json" in response.headers.get("Content-Type", "")

    @allure.title("Response time is under 3 seconds")
    @allure.severity(allure.severity_level.MINOR)
    def test_response_time(self, api_session, registered_user):
        response = api_session.post(API["login"], json={
            "userName": registered_user["userName"],
            "password": registered_user["password"],
        })
        assert response.elapsed.total_seconds() < 3, (
            f"Response too slow: {response.elapsed.total_seconds()}s"
        )