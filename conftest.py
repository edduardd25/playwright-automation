import pytest
from pages.login_page import LoginPage

@pytest.fixture
def logged(page):
    login = LoginPage(page)
    login.goto()
    login.login('customer@practicesoftwaretesting.com', 'welcome01')
    page.wait_for_url('**/account**')
    return page