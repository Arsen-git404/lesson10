"""Page Object для страницы медленного калькулятора."""

from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class CalculatorPage:
    """Страница slow calculator.

    URL: https://bonigarcia.dev/selenium-webdriver-java/slow-calculator.html
    """

    URL = "https://bonigarcia.dev/selenium-webdriver-java/slow-calculator.html"

    # Локаторы:
    DELAY_INPUT = (By.CSS_SELECTOR, "#delay")
    SCREEN = (By.CSS_SELECTOR, ".screen")

    def __init__(self, driver) -> None:
        """Инициализация.

        :param driver: экземпляр Selenium WebDriver.
        :type driver: selenium.webdriver.remote.webdriver.WebDriver
        """
        self.driver = driver
        self.wait = WebDriverWait(driver, 60)

    def open(self) -> None:
        """Открывает страницу калькулятора.

        :return: None
        :rtype: None
        """
        self.driver.get(self.URL)

    def set_delay(self, seconds: int) -> None:
        """Устанавливает задержку выполнения операций.

        :param seconds: задержка в секундах.
        :type seconds: int
        :return: None
        :rtype: None
        """
        delay_input = self.wait.until(EC.element_to_be_clickable(self.DELAY_INPUT))
        delay_input.clear()
        delay_input.send_keys(str(seconds))

    def press(self, label: str) -> None:
        """Нажимает кнопку по тексту на ней.

        :param label: текст кнопки (например '7', '+', '=').
        :type label: str
        :return: None
        :rtype: None
        """
        xpath = f"//button[normalize-space()='{label}'] | //span[normalize-space()='{label}']"
        button = self.wait.until(EC.element_to_be_clickable((By.XPATH, xpath)))
        button.click()

    def get_screen_text(self) -> str:
        """Возвращает текст с экрана калькулятора.

        :return: текст на экране.
        :rtype: str
        """
        screen = self.wait.until(EC.presence_of_element_located(self.SCREEN))
        return screen.text.strip()

    def wait_until_screen_shows(self, expected: str, timeout: int = 60) -> str:
        """Ждёт, пока на экране появится нужный текст.

        :param expected: ожидаемое значение.
        :type expected: str
        :param timeout: таймаут ожидания в секундах.
        :type timeout: int
        :return: итоговый текст с экрана.
        :rtype: str
        """
        screen = self.wait.until(EC.presence_of_element_located(self.SCREEN))
        WebDriverWait(self.driver, timeout).until(
            lambda d: screen.text.strip() == expected
        )
        return screen.text.strip()
