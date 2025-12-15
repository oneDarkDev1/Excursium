from selenium.webdriver.common.by import By


class AuthPageLocators:
    email_field = (By.XPATH, "//input[contains(@class, 'form-control')]")
    password_field = (By.XPATH, "//input[@name = 'password']")