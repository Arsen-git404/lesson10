"""Тесты для медленного калькулятора."""

import allure

from pages.calculator_page import CalculatorPage


@allure.title("Сложение 7 + 8 в медленном калькуляторе")
@allure.description("Проверяем, что при задержке 45 секунд калькулятор считает 7 + 8 = 15.")
@allure.feature("Slow Calculator")
@allure.severity(allure.severity_level.CRITICAL)
def test_slow_calculator_addition(driver) -> None:
    """Пошаговый тест сложения 7 и 8.

    :param driver: фикстура с веб-драйвером.
    :type driver: selenium.webdriver.remote.webdriver.WebDriver
    :return: None
    :rtype: None
    """
    page = CalculatorPage(driver)

    with allure.step("Открыть страницу калькулятора"):
        page.open()

    with allure.step("Установить задержку 45 секунд"):
        page.set_delay(45)

    with allure.step("Нажать последовательность 7 + 8 ="):
        page.press("7")
        page.press("+")
        page.press("8")
        page.press("=")

    with allure.step("Дождаться результата 15"):
        result = page.wait_until_screen_shows("15", timeout=60)

    with allure.step("Проверить, что результат равен 15"):
        assert result == "15"
