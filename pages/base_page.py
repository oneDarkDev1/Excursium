
from selenium.webdriver.support.wait import WebDriverWait


class BasePage:
    def __init__(self, driver, url, timeout = 10):
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)
        self.url = url