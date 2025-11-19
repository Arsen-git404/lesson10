"""Страница авторизации магазина SauceDemo."""

from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class SwagLoginPage:
    """Page Object для https://www.saucedemo.com/."""

    URL = "https://www.saucedemo.com/"

    USERNAME = (By.ID, "user-name")
    PASSWORD = (By.ID, "password")
    LOGIN_BTN = (By.ID, "login-button")

    def __init__(self, driver) -> None:
        """Инициализация.

        :param driver: веб-драйвер.
        :type driver: selenium.webdriver.remote.webdriver.WebDriver
        """
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def open(self) -> None:
        """Открывает страницу логина.

        :return: None
        :rtype: None
        """
        self.driver.get(self.URL)

    def login(self, username: str, password: str) -> None:
        """Выполняет авторизацию.

        :param username: логин.
        :type username: str
        :param password: пароль.
        :type password: str
        :return: None
        :rtype: None
        """
        user_input = self.wait.until(EC.element_to_be_clickable(self.USERNAME))
        pwd_input = self.driver.find_element(*self.PASSWORD)
        login_btn = self.driver.find_element(*self.LOGIN_BTN)

        user_input.clear()
        user_input.send_keys(username)
        pwd_input.clear()
        pwd_input.send_keys(password)
        login_btn.click()
