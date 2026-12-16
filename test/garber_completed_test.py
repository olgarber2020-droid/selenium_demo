"""Тест приложения To do list: sky-todo-list.herokuapp.com."""
import time

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

URL = "https://sky-todo-list.herokuapp.com/"


def test_add_task():
    """Проверяем, что новая задача добавляется в список."""
    from selenium.webdriver.chrome.options import Options  # добавьте вверху файла, к импортам

options = Options()
options.add_argument("--headless=new")
options.add_argument("--no-sandbox")
options.add_argument("--disable-dev-shm-usage")
driver = webdriver.Chrome(options=options)

    wait = WebDriverWait(driver, 20)
    task_name = f"Задача Гарбер {int(time.time())}"
    try:
        driver.get(URL)

        field = wait.until(EC.presence_of_element_located(
            (By.CSS_SELECTOR, "input.input")
        ))
        field.send_keys(task_name)
        field.send_keys(Keys.ENTER)

        task = wait.until(EC.visibility_of_element_located(
            (By.XPATH, f"//*[contains(text(), '{task_name}')]")
        ))
        assert task.is_displayed(), "Добавленная задача не отобразилась"
    finally:
        driver.quit()
