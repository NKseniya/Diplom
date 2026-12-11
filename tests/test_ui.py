import allure
import pytest

from pages import project_page
from pages.board_page import BoardPage
from pages.login_page import LoginPage
from pages.project_page import ProjectPage
from auth import login, password

BASE_URL = "https://ru.yougile.com/team"


@pytest.mark.ui
@allure.story("Проекты")
@allure.title("Создание нового проекта")
def test_create_project_positive(driver):
    projects = ProjectPage(driver)
    login_page = LoginPage(driver)
    title = "AutotestUI_проект"

    with allure.step("Создать проект с названием"):
        login_page.open()
        login_page.login(login, password)
    with allure.step("Создать проект с названием"):
        projects.create_project(title)

    with allure.step("Проверить, что открылась страница созданного проекта"):
        current_name = projects.get_current_project_name()
        assert title in current_name

@pytest.mark.ui
@allure.story("Проекты")
@allure.title("Создание проекта с пробелами вместо названия")
def test_create_project_negative(driver):
    projects = ProjectPage(driver)
    login_page = LoginPage(driver)
    title = "  "

    with allure.step("Создать проект с названием"):
        login_page.open()
        login_page.login(login, password)
    with allure.step("Создание проекта с пробелами вместо названия"):
        projects.create_project_nosubmit(title)

    with allure.step("Проверить, что кнопка добавления проекта не активна"):
        assert not projects.is_button_active()

@pytest.mark.ui
@allure.feature("Задачи")
@allure.story("Добавление задачи")
@allure.title("Успешное добавление задачи в проект")
def test_add_task_to_project_positive(
        driver
) -> None:
    project_title = "UI Autotest Project For Task"
    task_title = "UI Autotest Task"

    with allure.step(f"Создать проект '{project_title}'"):
        project_page.create_project(project_title)

    with allure.step(f"Добавить задачу '{task_title}'"):
        project_page.add_task(task_title)

    with allure.step("Проверить, что задача появилась на доске"):
        tasks = project_page.get_task_titles()
        assert task_title in tasks

