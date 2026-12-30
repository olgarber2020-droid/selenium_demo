"""Page-объект страницы логина SauceDemo."""

from selenium.webdriver.common.by import By

from lesson_10.pages.base_page import BasePage


class LoginPage(BasePage):
    """Страница авторизации."""

    USERNAME = (By.ID, "user-name")
    PASSWORD = (By.ID, "password")
    LOGIN_BTN = (By.ID, "login-button")
    ERROR = (By.CSS_SELECTOR, "[data-test='error']")

    def open(self) -> None:
        """Открывает страницу логина.

        :return: None
        """
        self.driver.get("https://www.saucedemo.com/")

    def login(self, username: str, password: str) -> None:
        """Выполняет вход.

        :param username: логин пользователя.
        :param password: пароль.
        :return: None
        """
        self.type(self.USERNAME, username)
        self.type(self.PASSWORD, password)
        self.click(self.LOGIN_BTN)

    def get_error(self) -> str:
        """Возвращает текст ошибки.

        :return: текст ошибки.
        """
        return self.find(self.ERROR).text
