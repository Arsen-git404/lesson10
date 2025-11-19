"""Страница корзины магазина SauceDemo."""

from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class SwagCartPage:
    """Page Object для страницы Cart."""

    CHECKOUT_BTN = (By.ID, "checkout")

    def __init__(self, driver) -> None:
        """Инициализация.

        :param driver: веб-драйвер.
        :type driver: selenium.webdriver.remote.webdriver.WebDriver
        """
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def click_checkout(self) -> None:
        """Нажимает кнопку Checkout.

        :return: None
        :rtype: None
        """
        btn = self.wait.until(EC.element_to_be_clickable(self.CHECKOUT_BTN))
        btn.click()
