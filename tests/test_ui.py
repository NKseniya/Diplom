import allure
import pytest

from pages.board_page import BoardPage
from pages.login_page import LoginPage
from pages.project_page import ProjectPage
from auth import login, password

BASE_URL = "https://ru.yougile.com/team"

def _clean_header(header: str) -> str:
    """Убирает оформление шапки YouGile: префикс 'Проект',
    кавычки-ёлочки и многоточие обрезки."""
    return (
        header
        .replace("Проект", "")
        .replace("\u201c", "")   # левая «ёлочка»
        .replace("\u201d", "")   # правая «ёлочка»
        .replace("\u2026", "")   # …
        .strip()
    )

def test_project_name_when_task_added_then_header_shows_same_project(driver) -> None:
    """После создания задачи шапка по-прежнему показывает этот проект."""
    project_title = "UI AT Projects Header"
    task_title = "UI AT Task Header"
    login_page = LoginPage(driver)
    projects = ProjectPage(driver)
    board = BoardPage(driver)

    with allure.step("Войти в систему"):
        login_page.open()
        login_page.login(login, password)

    with allure.step(f"Создать проект '{project_title}'"):
        projects.create_project(project_title)

    with allure.step(f"Добавить задачу '{task_title}' в первую колонку"):
        board.add_task(title=task_title)

    with allure.step("Проверить, что в шапке осталось название этого проекта"):
        current_name = _clean_header(projects.get_current_project_name())
        assert project_title.startswith(current_name) and current_name, (
            f"В шапке '{current_name}', ожидали проект '{project_title}'"
        )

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
def test_add_task_to_project_positive(driver) -> None:
    """Задача, созданная в первой колонке, видна на доске этого проекта.
    """
    project_title = "UI Autotest Project For Task"
    task_title = "UI Autotest Task"
    login_page = LoginPage(driver)
    projects = ProjectPage(driver)
    board = BoardPage(driver)

    with allure.step("Войти в систему"):
        login_page.open()
        login_page.login(login, password)

    with allure.step(f"Создать проект '{project_title}'"):
        projects.create_project(project_title)

    with allure.step(f"Добавить задачу '{task_title}' в первую колонку"):
        board.add_task(title=task_title)

    with allure.step("Проверить, что задача появилась в первой колонке"):
        assert board.task_exists_in_column(0, task_title), (
            f"Задача '{task_title}' не отображается в первой колонке доски"
        )


@pytest.mark.ui
@allure.story("Проекты")
@allure.title("Кнопка добавления проекта активна, если название заполнено")
def test_create_project_when_title_filled_then_submit_button_is_active(driver) -> None:
    """Непустое название включает кнопку создания проекта.

    Используются те же методы, что и в проверке названия из пробелов:
    форма открывается без отправки, затем читается состояние кнопки.
    """
    projects = ProjectPage(driver)
    login_page = LoginPage(driver)
    title = "AutotestUI_кнопка_активна"

    with allure.step("Войти в систему"):
        login_page.open()
        login_page.login(login, password)

    with allure.step("Открыть форму и ввести название, не отправляя её"):
        projects.create_project_nosubmit(title)

    with allure.step("Проверить, что кнопка добавления проекта активна"):
        assert projects.is_button_active(), (
            "Кнопка 'Добавить проект' неактивна при заполненном названии"
        )

@pytest.mark.ui
@allure.story("Проекты")
@allure.title("Название проекта остаётся в шапке после добавления задачи")

def test_project_name_when_task_added_then_header_shows_same_project(driver) -> None:
    """После создания задачи шапка по-прежнему показывает этот проект."""
    project_title = "UI AT Projects Header"
    task_title = "UI AT Task Header"
    login_page = LoginPage(driver)
    projects = ProjectPage(driver)
    board = BoardPage(driver)

    with allure.step("Войти в систему"):
        login_page.open()
        login_page.login(login, password)

    with allure.step(f"Создать проект '{project_title}'"):
        projects.create_project(project_title)

    with allure.step(f"Добавить задачу '{task_title}' в первую колонку"):
        board.add_task(title=task_title)

    with allure.step("Проверить, что в шапке осталось название этого проекта"):
        current_name = _clean_header(projects.get_current_project_name())
        assert project_title.startswith(current_name) and current_name, (
            f"В шапке '{current_name}', ожидали проект '{project_title}'"
        )
