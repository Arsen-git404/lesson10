"""Страница со списком товаров магазина SauceDemo."""

from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class SwagInventoryPage:
    """Page Object для страницы inventory."""

    CART_ICON = (By.CLASS_NAME, "shopping_cart_link")

    def __init__(self, driver) -> None:
        """Инициализация.

        :param driver: веб-драйвер.
        :type driver: selenium.webdriver.remote.webdriver.WebDriver
        """
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def add_to_cart(self, product_name: str) -> None:
        """Добавляет товар в корзину по имени.

        :param product_name: название товара на сайте.
        :type product_name: str
        :return: None
        :rtype: None
        """
        xpath = (
            "//div[text()='{name}']/ancestor::div[@class='inventory_item']//button"
        ).format(name=product_name)

        button = self.wait.until(EC.element_to_be_clickable((By.XPATH, xpath)))
        button.click()

    def go_to_cart(self) -> None:
        """Переходит в корзину по иконке в шапке сайта.

        :return: None
        :rtype: None
        """
        cart_icon = self.wait.until(EC.element_to_be_clickable(self.CART_ICON))
        cart_icon.click()
