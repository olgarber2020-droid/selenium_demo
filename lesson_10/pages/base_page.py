"""Базовый класс для всех Page-объектов."""

from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.remote.webelement import WebElement
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class BasePage:
    """Базовый класс страницы с общими методами ожидания."""

    def __init__(self, driver: WebDriver) -> None:
        """Инициализирует страницу.

        :param driver: экземпляр WebDriver.
        :return: None
        """
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def find(self, locator: tuple[str, str]) -> WebElement:
        """Находит элемент по локатору с ожиданием.

        :param locator: кортеж (By, значение).
        :return: найденный WebElement.
        """
        return self.wait.until(EC.presence_of_element_located(locator))

    def click(self, locator: tuple[str, str]) -> None:
        """Кликает по элементу.

        :param locator: кортеж (By, значение).
        :return: None
        """
        self.wait.until(EC.element_to_be_clickable(locator)).click()

    def type(self, locator: tuple[str, str], text: str) -> None:
        """Вводит текст в поле.

        :param locator: кортеж (By, значение).
        :param text: вводимый текст.
        :return: None
        """
        element = self.find(locator)
        element.clear()
        element.send_keys(text)
