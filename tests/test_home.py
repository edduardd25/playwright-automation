from pages.home_page import HomePage
from playwright.sync_api import expect
import pytest

def test_search(logged):
    src = HomePage(logged)
    src.goto()
    assert 'product' not in src.page.url
    src.search('Pliers')
    expect(src.page.locator('a.card').first).to_contain_text('Pliers')
    src.page.locator('a.card').first.click()
    src.page.wait_for_url('**/product**')

def test_search_no_results(logged):
    src = HomePage(logged)
    src.goto()
    src.search('noResult')
    expect(src.page.locator('[data-test="search-result-count"]')).to_contain_text('0 products found')


@pytest.mark.parametrize('sort_value', ['price,asc', 'price,desc'])
def test_sort_by_price(logged, sort_value):
    sort = HomePage(logged)
    sort.goto()
    sort.sort_by(sort_value)

    prices_text = sort.get_all_prices()
    prices_numbers = [float(price.replace('$', '')) for price in prices_text]

    if 'asc' in sort_value:
        assert prices_numbers == sorted(prices_numbers)
    else:
        assert prices_numbers == sorted(prices_numbers, reverse=True)



def test_filter_by_category(logged):
    filter = HomePage(logged)
    filter.goto()

    count_all = filter.count_products()
    filter.filter_by_category('Hammer')  
    count_after = filter.count_products()
    assert count_after < count_all

def test_filter_by_sustainability(logged):
    sus = HomePage(logged)
    sus.goto()

    all_products = sus.count_products()
    sus.filter_sustainability('Eco-Friendly Products')

    filtered_count = sus.count_products()
    eco_badges = sus.count_eco_badges()

    assert filtered_count == eco_badges


def test_language(logged):
    lang = HomePage(logged)
    lang.goto()

    lang.change_language('es')

    expect(lang.page.locator('[data-test="nav-contact"]')).to_contain_text('Contacto')


def test_contact(page):
    cont = HomePage(page)
    cont.goto()

    data = {
        'first_name' : 'John',
        'last_name' : 'Smith',
        'email' : 'johnsmith@gmail.com',
        'message' : 'This message is long enought to pass the 50 characters validation '
    }

    cont.contact(data, 'Return')
    expect(cont.page.locator('[role="alert"]')).to_contain_text('Thanks for your message! We will contact you shortly.')



def test_wrong_contact(page):
    cont = HomePage(page)
    cont.goto()

    data = {
        'first_name' : '',
        'last_name' : '',
        'email' : 'wrongmail',
        'message' : 'not long enought'
    }

    cont.contact(data, '')

    expect(cont.page.locator('#first_name_alert')).to_contain_text('First name is required')
    expect(cont.page.locator('[data-test="last-name-error"]')).to_contain_text('Last name is required')
    expect(cont.page.locator('#email_alert')).to_contain_text('Email format is invalid')
    expect(cont.page.locator('[data-test="subject-error"]')).to_contain_text('Subject is required')
    expect(cont.page.locator('#message_alert')).to_contain_text('Message must be minimal 50 characters')

