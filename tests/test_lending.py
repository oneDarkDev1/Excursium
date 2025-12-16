import time

import pytest
from selenium import webdriver
from selenium.common import TimeoutException, NoSuchElementException
from selenium.webdriver import Keys
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait
from pages.lending_page import LendPage
from pages.locators import LendingPageLocators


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

@pytest.mark.parametrize("input", ["Чистая линия"])
def test_search_excursion(selenium, input):
    lend_page = LendPage(selenium)
    lend_page.search_field.send_keys(input)
    lend_page.search_field.send_keys(Keys.RETURN)
    assert "https://excursium.com/ekskursii-dlya-shkolnikov/list" in selenium.current_url
    assert selenium.find_element(By.XPATH, "//input[@id = 'search']").text == input
