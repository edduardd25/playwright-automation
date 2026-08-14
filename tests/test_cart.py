from pages.cart_page import CartPage
from playwright.sync_api import expect
import pytest

def test_add_to_cart(logged):
    cart = CartPage(logged)
    cart.add_to_cart()
    expect(cart.page.locator('#toast-container')).to_have_text('Product added to shopping cart.')

    cart.goto_cart()
    assert 'checkout' in cart.page.url

    cart.checkout_proceed()

    data = {
    'country': 'United States of America (the)',
    'postal_code': '10009',
    'house_number': '23'
}
    cart.checkout_address(data)

    cart.payment('Cash on Delivery')
    expect(cart.page.locator('[data-test="payment-success-message"]')).to_have_text('Payment was successful')




    