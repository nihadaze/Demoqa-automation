"""
API Tests — BookStore API
Endpoints: /BookStore/v1/Books, /BookStore/v1/Book
"""
import allure
import pytest
import requests
from config import API


@allure.feature("BookStore API")
@allure.story("Books")
@pytest.mark.api
class TestBookStoreAPI:

    @allure.title("Get all books — 200 OK")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_get_all_books(self, api_session):
        response = api_session.get(API["books"])
        assert response.status_code == 200
        body = response.json()
        assert "books" in body
        assert len(body["books"]) > 0

    @allure.title("Books list contains required fields")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_books_have_required_fields(self, api_session):
        response = api_session.get(API["books"])
        books = response.json()["books"]
        required_fields = ["isbn", "title", "subTitle", "author",
                           "publish_date", "publisher", "pages", "description", "website"]
        for book in books:
            for field in required_fields:
                assert field in book, f"Field '{field}' missing from book: {book.get('title')}"

    @allure.title("Get single book by ISBN — 200 OK")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_get_single_book(self, api_session):
        # Get first book's ISBN from the books list
        books_response = api_session.get(API["books"])
        isbn = books_response.json()["books"][0]["isbn"]

        response = api_session.get(API["book"], params={"ISBN": isbn})
        assert response.status_code == 200
        body = response.json()
        assert body["isbn"] == isbn

    @allure.title("Get book with invalid ISBN — 400 Bad Request")
    @allure.severity(allure.severity_level.NORMAL)
    def test_get_book_invalid_isbn(self, api_session):
        response = api_session.get(API["book"], params={"ISBN": "INVALID-ISBN-000"})
        assert response.status_code == 400
        body = response.json()
        assert "message" in body

    @allure.title("Get book without ISBN param — 400 Bad Request")
    @allure.severity(allure.severity_level.NORMAL)
    def test_get_book_no_isbn(self, api_session):
        response = api_session.get(API["book"])
        assert response.status_code == 400

    @allure.title("Books list has at least 6 books")
    @allure.severity(allure.severity_level.NORMAL)
    def test_books_count(self, api_session):
        response = api_session.get(API["books"])
        books = response.json()["books"]
        assert len(books) >= 6, f"Expected at least 6 books, got {len(books)}"

    @allure.title("Each book has non-empty title and author")
    @allure.severity(allure.severity_level.NORMAL)
    def test_books_title_author_not_empty(self, api_session):
        response = api_session.get(API["books"])
        books = response.json()["books"]
        for book in books:
            assert book["title"].strip() != "", f"Empty title found: {book}"
            assert book["author"].strip() != "", f"Empty author found: {book}"

    @allure.title("Each book has valid page count > 0")
    @allure.severity(allure.severity_level.MINOR)
    def test_books_pages_positive(self, api_session):
        response = api_session.get(API["books"])
        books = response.json()["books"]
        for book in books:
            assert book["pages"] > 0, f"Invalid page count for: {book['title']}"

    @allure.title("Books API response time under 3 seconds")
    @allure.severity(allure.severity_level.MINOR)
    def test_books_response_time(self, api_session):
        response = api_session.get(API["books"])
        assert response.elapsed.total_seconds() < 3, (
            f"Response too slow: {response.elapsed.total_seconds()}s"
        )

    @allure.title("Books response Content-Type is JSON")
    @allure.severity(allure.severity_level.MINOR)
    def test_books_content_type(self, api_session):
        response = api_session.get(API["books"])
        assert "application/json" in response.headers.get("Content-Type", "")


@allure.feature("BookStore API")
@allure.story("User Books")
@pytest.mark.api
class TestUserBooksAPI:

    @allure.title("Add book to user collection — 201 Created")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_add_book_to_collection(self, api_session, registered_user, auth_headers):
        # Get user ID
        token_response = api_session.post(API["login"], json={
            "userName": registered_user["userName"],
            "password": registered_user["password"],
        })
        user_id = token_response.json().get("userId")

        # Get a book ISBN
        books = api_session.get(API["books"]).json()["books"]
        isbn = books[0]["isbn"]

        response = api_session.post(
            API["favorites"],
            json={"userId": user_id, "collectionOfIsbns": [{"isbn": isbn}]},
            headers=auth_headers,
        )
        assert response.status_code in [201, 200], (
            f"Expected 201, got {response.status_code}. Body: {response.text}"
        )

    @allure.title("Add book without auth — 401 Unauthorized")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_add_book_without_auth(self, api_session):
        books = api_session.get(API["books"]).json()["books"]
        isbn = books[0]["isbn"]
        response = api_session.post(
            API["favorites"],
            json={"userId": "fake-id", "collectionOfIsbns": [{"isbn": isbn}]},
        )
        assert response.status_code == 401, (
            f"Expected 401, got {response.status_code}"
        )

    @allure.title("Add book with invalid ISBN — 400 Bad Request")
    @allure.severity(allure.severity_level.NORMAL)
    def test_add_book_invalid_isbn(self, api_session, registered_user, auth_headers):
        token_response = api_session.post(API["login"], json={
            "userName": registered_user["userName"],
            "password": registered_user["password"],
        })
        user_id = token_response.json().get("userId")

        response = api_session.post(
            API["favorites"],
            json={"userId": user_id, "collectionOfIsbns": [{"isbn": "INVALID000"}]},
            headers=auth_headers,
        )
        assert response.status_code == 400, (
            f"Expected 400, got {response.status_code}"
        )

    @allure.title("Delete all books from user collection — 204 No Content")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_delete_all_books(self, api_session, registered_user, auth_headers):
        token_response = api_session.post(API["login"], json={
            "userName": registered_user["userName"],
            "password": registered_user["password"],
        })
        user_id = token_response.json().get("userId")

        response = api_session.delete(
            API["favorites"],
            params={"UserId": user_id},
            headers=auth_headers,
        )
        assert response.status_code == 204, (
            f"Expected 204, got {response.status_code}. Body: {response.text}"
        )