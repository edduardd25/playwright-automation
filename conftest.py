import pytest
from pages.login_page import LoginPage

@pytest.fixture
def logged(page):
    login = LoginPage(page)
    login.goto()
    login.login('randommail123@gmail.com', 'Randompassword!20')
    page.wait_for_url('**/account**')
    return page