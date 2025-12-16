from pages.base_page import BasePage
from .locators import AuthPageLocators


class AuthPage(BasePage):
    def __init__(self, driver, timeout = 10):
        super().__init__(driver, timeout)
        url = "https://excursium.com/Client/Login"
        driver.get(url)

    @property
    def email_field(self):
        return self.driver.find_element(*AuthPageLocators.email_field)

    @property
    def password_field(self):
        return self.driver.find_element(*AuthPageLocators.password_field)
    @property
    def login_bttn(self):
        return self.driver.find_element(*AuthPageLocators.login_bttn)