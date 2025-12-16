from pages.base_page import BasePage
from pages.locators import LendingPageLocators


# from .locators import


class LendPage(BasePage):
    def __init__(self, driver, timeout = 10):
        super().__init__(driver, timeout)
        url = "https://excursium.com/"
        driver.get(url)

    @property
    def search_field(self):
        return self.driver.find_element(*LendingPageLocators.search_field)