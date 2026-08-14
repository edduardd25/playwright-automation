import pytest
from pages.login_page import LoginPage
from playwright.sync_api import expect


def test_login(page):
    log = LoginPage(page)
    log.goto()
    log.login('customer@practicesoftwaretesting.com', 'welcome01')
    page.wait_for_url('**/account**')
    assert 'account' in page.url


def test_show_pass(page):
    sh = LoginPage(page)
    sh.goto()
    sh.page.locator('#password').fill('test123')
    expect(sh.page.locator('#password')).to_have_attribute('type', 'password')
    sh.show_pass()
    expect(sh.page.locator('#password')).to_have_attribute('type', 'text')


def test_login_wrong_pass(page):
    log = LoginPage(page)
    log.goto()
    log.login('customer@practicesoftwaretesting.com','wrongpassword')
    expect(page.locator('.help-block')).to_be_visible()
    assert '/account' not in page.url
    expect(page.locator('.help-block')).to_have_text('Invalid email or password')


def test_login_wrong_mail_format(page):
    log = LoginPage(page)
    log.goto()
    log.login('wrongmailformat', 'welcome01')
    expect(page.locator('#email-error')).to_be_visible()
    assert '/login' in page.url
    expect(page.locator('#email-error')).to_have_text('Email format is invalid')
    assert '/account' not in page.url


def test_login_blank(page):
    log = LoginPage(page)
    log.goto()
    log.login('', '')
    expect(page.locator('#email-error')).to_have_text('Email is required')
    expect(page.locator('[data-test="password-error"]')).to_have_text('Password is required')
    assert '/account' not in page.url

    