"""Тест приложения To do list: sky-todo-list.herokuapp.com."""
import time

import allure
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

URL = "https://sky-todo-list.herokuapp.com/"


@allure.title("Новая задача добавляется в список")
@allure.feature("To do list")
@allure.severity(allure.severity_level.CRITICAL)
def test_add_task():
    """Проверяем, что новая задача добавляется в список."""
    options = Options()
    options.add_argument("--headless=new")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    driver = webdriver.Chrome(options=options)

    wait = WebDriverWait(driver, 20)
    task_name = f"Задача Гарбер {int(time.time())}"
    try:
        with allure.step("Открыть страницу приложения"):
            driver.get(URL)

        with allure.step(f"Ввести задачу '{task_name}' и нажать Enter"):
            field = wait.until(EC.presence_of_element_located(
                (By.CSS_SELECTOR, "input.input")
            ))
            field.send_keys(task_name)
            field.send_keys(Keys.ENTER)

        with allure.step("Проверить, что задача отобразилась в списке"):
            task = wait.until(EC.visibility_of_element_located(
                (By.XPATH, f"//*[contains(text(), '{task_name}')]")
            ))
            assert task.is_displayed(), "Добавленная задача не отобразилась"

    finally:
        allure.attach(
            driver.get_screenshot_as_png(),
            name="screenshot",
            attachment_type=allure.attachment_type.PNG,
        )
        driver.quit()
