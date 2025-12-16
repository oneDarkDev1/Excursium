import pytest
from selenium import webdriver
from selenium.common import TimeoutException, NoSuchElementException
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait

from pages.auth_page import AuthPage
from pages.locators import AuthPageLocators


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

@pytest.mark.parametrize("email, password, res", [("onedarktest@gmail.com", "12345678", "pass"), ("onedarktest@gmail.com", "123456789", "fail"),
                                             ("", "12345678", "fail")]
                         )
def test_auth(selenium, email, password, res):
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
    auth_page.email_field.send_keys(email)

    wait.until(
        EC.presence_of_element_located(AuthPageLocators.password_field)
    )
    auth_page.password_field.send_keys(password)

    auth_page.login_bttn.click()

    if res == "pass":
        wait.until(EC.url_to_be("https://excursium.com/Account/Dashboard"))
        assert selenium.find_element(By.XPATH, "//h1[text() = 'Информационная панель']")

    elif res == "fail":
        wait.until(EC.presence_of_element_located((By.XPATH, "//div[text() = ' Ошибка авторизации. Пожалуйста, попробуйте еще раз.']")))
        assert selenium.find_element(By.XPATH, "//div[text() = ' Ошибка авторизации. Пожалуйста, попробуйте еще раз.']")




