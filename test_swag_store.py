"""Тест оформления заказа в магазине SauceDemo."""

import allure

from pages.swag_login_page import SwagLoginPage
from pages.swag_inventory_page import SwagInventoryPage
from pages.swag_cart_page import SwagCartPage
from pages.swag_checkout_page import SwagCheckoutPage


@allure.title("Оформление заказа с тремя товарами в SauceDemo")
@allure.description(
    "Логин стандартным пользователем, добавление трёх товаров в корзину и проверка "
    "итоговой суммы $58.29."
)
@allure.feature("SauceDemo Store")
@allure.severity(allure.severity_level.BLOCKER)
def test_swag_store_checkout(driver) -> None:
    """Полный сценарий покупки.

    :param driver: фикстура с веб-драйвером.
    :type driver: selenium.webdriver.remote.webdriver.WebDriver
    :return: None
    :rtype: None
    """
    login_page = SwagLoginPage(driver)
    inventory_page = SwagInventoryPage(driver)
    cart_page = SwagCartPage(driver)
    checkout_page = SwagCheckoutPage(driver)

    with allure.step("Открыть страницу авторизации"):
        login_page.open()

    with allure.step("Авторизоваться пользователем standard_user"):
        login_page.login("standard_user", "secret_sauce")

    with allure.step("Добавить три товара в корзину"):
        inventory_page.add_to_cart("Sauce Labs Backpack")
        inventory_page.add_to_cart("Sauce Labs Bolt T-Shirt")
        inventory_page.add_to_cart("Sauce Labs Onesie")

    with allure.step("Перейти в корзину"):
        inventory_page.go_to_cart()

    with allure.step("Нажать кнопку Checkout"):
        cart_page.click_checkout()

    with allure.step("Заполнить личные данные покупателя"):
        checkout_page.fill_information("Arsen", "Testov", "12345")

    with allure.step("Считать итоговую сумму заказа"):
        total = checkout_page.get_total_price()

    with allure.step("Проверить, что сумма равна 58.29"):
        assert total == "58.29", f"Ожидали 58.29, а получили {total}"
