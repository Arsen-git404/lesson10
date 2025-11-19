"""Шаги оформления заказа (checkout) в магазине SauceDemo."""

from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class SwagCheckoutPage:
    """Page Object для шагов Checkout."""

    FIRST_NAME = (By.ID, "first-name")
    LAST_NAME = (By.ID, "last-name")
    POSTAL_CODE = (By.ID, "postal-code")
    CONTINUE_BTN = (By.ID, "continue")
    TOTAL_LABEL = (By.CLASS_NAME, "summary_total_label")

    def __init__(self, driver) -> None:
        """Инициализация.

        :param driver: веб-драйвер.
        :type driver: selenium.webdriver.remote.webdriver.WebDriver
        """
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def fill_information(self, first_name: str, last_name: str, postal_code: str) -> None:
        """Заполняет форму с личными данными.

        :param first_name: имя.
        :type first_name: str
        :param last_name: фамилия.
        :type last_name: str
        :param postal_code: индекс.
        :type postal_code: str
        :return: None
        :rtype: None
        """
        first = self.wait.until(EC.element_to_be_clickable(self.FIRST_NAME))
        first.send_keys(first_name)

        self.driver.find_element(*self.LAST_NAME).send_keys(last_name)
        self.driver.find_element(*self.POSTAL_CODE).send_keys(postal_code)
        self.driver.find_element(*self.CONTINUE_BTN).click()

    def get_total_price(self) -> str:
        """Возвращает итоговую сумму заказа без символа доллара.

        :return: сумма в виде строки, например '58.29'.
        :rtype: str
        """
        total_el = self.wait.until(EC.presence_of_element_located(self.TOTAL_LABEL))
        text = total_el.text  # например 'Total: $58.29'
        return text.split("$")[1]
