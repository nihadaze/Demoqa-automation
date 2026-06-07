**DemoQA Test Automation Framework**
A comprehensive test automation framework built for the DemoQA web application, covering both UI and API testing using Python, Selenium, Pytest, and Allure.
Tech Stack

**Python 3.11
Selenium 4 — UI automation
Pytest — test runner and framework
Requests — API testing
Allure — test reporting
Faker — test data generation
GitHub Actions — CI/CD pipeline**

What Was Tested
**UI Testing (Selenium + Page Object Model):**

Text Box — form fill and output verification
Check Box — tree selection and child node validation
Radio Button — selection state and mutual exclusivity
Web Tables — add, edit, delete, and search records
Buttons — single click, double click, and right click
Alerts — simple alert, confirm dialog, prompt input, and timer alert

**API Testing (Requests):**

Account API — user registration, token generation, authorization
BookStore API — get all books, get single book by ISBN, field validation, response time
User Books API — add books to collection, delete books, authentication checks

**Key Features**

Page Object Model (POM) architecture for maintainable UI tests
Reusable base page with explicit waits and JavaScript fallbacks
Automatic screenshot capture on test failure
Allure reports with test steps, severity levels, and visual charts
Random test data generation using Faker
Ad blocker utility to handle DemoQA overlays
CI/CD pipeline via GitHub Actions — runs on every push and publishes Allure report to GitHub Pages

**Test Coverage**

38 UI test cases
24 API test cases
62 total automated test cases
