import json

from selenium.webdriver.common.by import By
from typing import Generator
import allure
import os
import _json
import pytest
from dotenv import load_dotenv
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

load_dotenv(".env")

from api.api import YougileApi
from auth import token, base_url

@pytest.fixture
def api() -> YougileApi:
    """Возвращает клиента API'Yougile'."""
    return YougileApi(token=token, base_url=base_url)


@pytest.fixture
def project_id(api: YougileApi) -> Generator[str, None, None]:
    """Создаёт проект для теста и удаляет его после."""
    resp = api.create_project(title="Diploma test project")
    new_id = resp.json()["id"]

    yield new_id

    api.delete_project(new_id)


@pytest.fixture
def driver():
    options = Options()
    options.add_argument("--window-size=1920,1080")
    driver = webdriver.Chrome(options=options)
    driver.implicitly_wait(10)
    yield driver
    driver.quit()



@pytest.fixture
def login(driver, json=None):
    start_url = "https://ru.yougile.com/team"

    # Сначала грузим пустую страницу, чтобы домен был в контексте
    driver.get(start_url)

    # Восстанавливаем cookies
    if os.path.exists("session_cookies.json"):
        with open("session_cookies.json", "r", encoding="utf-8") as f:
            cookies = json.load(f)
        for cookie in cookies:
            # Selenium не любит httpOnly в некоторых случаях, но add_cookie обычно справляется
            driver.add_cookie(cookie)
    else:
        raise FileNotFoundError("Не найден session_cookies.json. Сначала запусти save_session.py и войди вручную.")

    # Обновляем страницу с восстановленными куки
    driver.refresh()

    with allure.step("Дождаться загрузки доски (появление колонок)"):
        wait = WebDriverWait(driver, 30)
        # Используем более надёжный селектор: ждём хотя бы одну колонку
        wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, ".board-column, .kanban-column")))

    return driver