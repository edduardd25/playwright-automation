from pages.base_page import BasePage

class LoginPage(BasePage):
    def goto(self):
        self.page.goto('https://practicesoftwaretesting.com/auth/login')
        self.page.wait_for_load_state("networkidle")

    def login(self, email, password):
        self.page.locator('#email').fill(email)
        self.page.locator('#password').fill(password)
        self.page.locator('[data-test="login-submit"]').click()

    def show_pass(self):
        self.page.locator('button.btn.btn-outline-secondary').click()