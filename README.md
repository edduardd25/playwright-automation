# Toolshop Playwright Automation

A Playwright test suite for the Toolshop demo app, covering the full user journey: from browsing and login, through favourites and checkout. Built as a hands-on project while learning UI automation with Python

## Stack
- Python
- Playwright
- Pytest

## Structure
- `pages/` – page objects (BasePage, LoginPage, HomePage, Favourites, CartPage)
- `tests/` – test files, one per page object
- `conftest.py` – `logged` fixture, handles login for tests that need an authenticated user
- `.github/workflows/tests.yml` – GitHub Actions CI, runs the suite on every push

## Running the tests

py -m pytest

## What's covered
- Login (valid, wrong password, invalid email format, blank fields, show/hide password)
- Favourites (add, add multiple, clear all)
- Search (with results, no results)
- Sort by price (ascending/descending)
- Filter by category and by sustainability
- Language switching
- Contact form (valid submission, validation errors)
- Full checkout flow (add to cart, address auto-fill, payment)

## Known limitation

CI runs (GitHub Actions) currently time out when reaching practicesoftwaretesting.com — 
the site appears to rate-limit or block requests from shared cloud/CI IP ranges. 
All tests pass reliably when run locally. This is a known limitation of testing 
against a public third-party demo site from CI, not an issue with the test suite itself.
