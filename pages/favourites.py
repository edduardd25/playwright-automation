from pages.base_page import BasePage
from playwright.sync_api import expect

class Favourites(BasePage):
    def AddToFavourites(self, index=0):
        self.page.goto('https://practicesoftwaretesting.com/')
        self.page.locator('a.card').nth(index).click()
        product_name = self.page.locator('[data-test="product-name"]').text_content().strip()
        self.page.locator('[data-test="add-to-favorites"]').click()
        expect(self.page.locator('[role="alert"]')).to_be_visible()
        return product_name

    def goto_favourites(self):
        self.page.goto('https://practicesoftwaretesting.com/')
        self.page.locator('#menu').click()
        self.page.locator('[data-test="nav-my-favorites"]').click()
        self.page.wait_for_load_state("networkidle")


    def clear_favourites(self):
        self.goto_favourites()

        remove_buttons = self.page.locator('[data-test="delete"]')
        count = remove_buttons.count()

        for i in range(count):
            remove_buttons.first.click()
            expect(remove_buttons).to_have_count(count - i - 1 )



    def get_fav_names(self):
        try:
            expect(self.page.locator('[data-test="product-name"]').first).to_be_visible(timeout=3000)
        except Exception:
            self.page.reload()
            self.page.wait_for_load_state("networkidle")
            try:
                expect(self.page.locator('[data-test="product-name"]').first).to_be_visible(timeout=3000)
            except Exception:
                return []
        return self.page.locator('[data-test="product-name"]').all_text_contents()