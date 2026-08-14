from pages.base_page import BasePage
from playwright.sync_api import expect

class HomePage(BasePage):
    def goto(self):
        self.page.goto('https://practicesoftwaretesting.com/')

    def search(self, product):
        self.page.locator('#search-query').fill(product)
        self.page.locator('[data-test="search-submit"]').click()

    def sort_by(self,value):
        self.page.locator('[aria-label="sort"]').select_option(value)

    def get_all_prices(self):
        return self.page.locator('[data-test="product-price"]').all_text_contents()

    def filter_by_category(self, category_name):
        self.page.get_by_label(category_name).check()
        self.page.wait_for_load_state("networkidle")

    def count_products(self):
        expect(self.page.locator('a.card').first).to_be_visible()
        return self.page.locator('a.card').count()

    def filter_sustainability(self, label):
        self.page.get_by_label(label).check()
        self.page.wait_for_load_state("networkidle")

    def count_eco_badges(self):
        return self.page.locator('[data-test="eco-badge"]').count()

    def change_language(self,lang_code):
        self.page.locator('#language').click()
        option = self.page.locator(f'[data-test="lang-{lang_code}"]')
        expect(option).to_be_visible()
        option.click()


    def contact(self, data, subject=None):
        self.page.locator('[data-test="nav-contact"]').click()
        self.page.locator('#first_name').fill(data['first_name'])
        self.page.locator('#last_name').fill(data['last_name'])
        self.page.locator('#email').fill(data['email'])
        if subject:
            self.page.locator('[data-test="subject"]').select_option(subject)
        self.page.locator('#message').fill(data['message'])
        self.page.locator('[data-test="contact-submit"]').click()
