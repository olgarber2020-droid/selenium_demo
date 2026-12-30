"""UI-тесты для SauceDemo с Allure-разметкой."""

import allure

from lesson_10.pages.login_page import LoginPage
from lesson_10.pages.inventory_page import InventoryPage


@allure.feature("Shop")
class TestShop:
    """Тесты для магазина SauceDemo."""

    @allure.title("Успешный вход в магазин")
    @allure.description(
        "Проверяет, что пользователь может войти и увидеть каталог."
        )
    @allure.severity(allure.severity_level.CRITICAL)
    def test_login(self, driver) -> None:
        """Проверка успешного входа.

        :param driver: WebDriver.
        :return: None
        """
        login = LoginPage(driver)
        with allure.step("Открыть страницу логина"):
            login.open()
        with allure.step("Ввести логин и пароль"):
            login.login("standard_user", "secret_sauce")
        inventory = InventoryPage(driver)
        with allure.step("Проверить заголовок каталога"):
            with allure.step("Получить заголовок"):
                title = inventory.get_title()
            with allure.step("Убедиться, что заголовок = Products"):
                assert title == "Products"

    @allure.title("Добавление товара в корзину")
    @allure.description(
        "Проверяет, что товар добавляется и счётчик корзины = 1."
        )
    @allure.severity(allure.severity_level.NORMAL)
    def test_add_to_cart(self, driver) -> None:
        """Проверка добавления товара в корзину.

        :param driver: WebDriver.
        :return: None
        """
        login = LoginPage(driver)
        with allure.step("Войти как standard_user"):
            login.open()
            login.login("standard_user", "secret_sauce")
        inventory = InventoryPage(driver)
        with allure.step("Добавить рюкзак в корзину"):
            inventory.add_backpack_to_cart()
        with allure.step("Проверить счётчик корзины"):
            with allure.step("Получить счётчик"):
                count = inventory.get_cart_count()
            with allure.step("Убедиться, что счётчик = 1"):
                assert count == "1"
