import time

from selenium.common import TimeoutException, NoSuchElementException
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait

from pages.locators import AuthPageLocators
from pages.auth_page import AuthPage
from selenium.webdriver.chrome.options import Options
import pytest
from selenium import webdriver


@pytest.fixture
def selenium():
    options = Options()
    options.add_argument("--disable-gpu")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-infobars")
    options.add_argument("--disable-extensions")
    options.add_argument("--log-level=3")

    driver = webdriver.Chrome(options=options)
    driver.set_window_size(1400, 900)
    yield driver
    driver.quit()

@pytest.mark.usefixtures("email, password", [("hakerplay906@gmail.com", "U92vDEXU3z"), ("onedarktest@gmail.com", "12345678")]
                         )
def test_auth(selenium):
    auth_page = AuthPage(driver = selenium)
    wait = WebDriverWait(selenium, 8)

    while True:
        try:
            wait.until(EC.presence_of_element_located(AuthPageLocators.email_field))
            break
        except TimeoutException or NoSuchElementException:
            continue

    wait.until(
        EC.presence_of_element_located(AuthPageLocators.email_field)
    )
    auth_page.email_field.send_keys("")

    wait.until(
        EC.presence_of_element_located(AuthPageLocators.password_field)
    )
    auth_page.password_field.send_keys("123")


    time.sleep(10)

