"""Page-объект страницы каталога."""

from selenium.webdriver.common.by import By

from lesson_10.pages.base_page import BasePage


class InventoryPage(BasePage):
    """Страница списка товаров."""

    TITLE = (By.CLASS_NAME, "title")
    ADD_TO_CART_BACKPACK = (By.ID, "add-to-cart-sauce-labs-backpack")
    CART_BADGE = (By.CLASS_NAME, "shopping_cart_badge")

    def get_title(self) -> str:
        """Возвращает заголовок страницы.

        :return: заголовок страницы.
        """
        return self.find(self.TITLE).text

    def add_backpack_to_cart(self) -> None:
        """Добавляет рюкзак в корзину.

        :return: None
        """
        self.click(self.ADD_TO_CART_BACKPACK)

    def get_cart_count(self) -> str:
        """Возвращает количество товаров в корзине.

        :return: число товаров (строкой).
        """
        return self.find(self.CART_BADGE).text
