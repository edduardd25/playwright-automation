from pages.base_page import BasePage
from playwright.sync_api import expect
import random

class CartPage(BasePage):
    def add_to_cart(self):
        add_button = None
        while True:
            self.page.goto('https://practicesoftwaretesting.com/')
            expect(self.page.locator('a.card').first).to_be_visible()
            count = self.page.locator('a.card').count()
            random_index = random.randint(0, count - 1)
            self.page.locator('a.card').nth(random_index).click()
            self.page.wait_for_url('**/product/**')
            self.page.wait_for_load_state("networkidle")

            add_button = self.page.locator('#btn-add-to-cart')
            if add_button.is_enabled():
                break

        add_button.click()
        
    def goto_cart(self):  
        expect(self.page.locator('[data-test="nav-cart"]')).to_be_visible()
        self.page.locator('[data-test="nav-cart"]').click()
        self.page.wait_for_url('**checkout**')

    def checkout_proceed(self):
        self.page.locator('[data-test="proceed-1"]').click()
        self.page.locator('[data-test="proceed-2"]').click()

    def checkout_address(self, data):
        self.page.locator('#country').select_option(data['country'])
        self.page.locator('#postal_code').fill(data['postal_code'])
        self.page.locator('#house_number').fill(data['house_number'])
        
        self.page.wait_for_load_state("networkidle")
        
        proceed_button = self.page.locator('[data-test="proceed-3"]')
        expect(proceed_button).to_be_enabled()
        proceed_button.click()

    def payment(self, payment):
        self.page.locator('[data-test="payment-method"]').select_option(payment)
        finish_button = self.page.locator('[data-test="finish"]')
        expect(finish_button).to_be_enabled()
        finish_button.click()


