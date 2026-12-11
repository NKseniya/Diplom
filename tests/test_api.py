import allure
import pytest

from api.api import YougileApi


@pytest.mark.api
@allure.story("Проекты")
@allure.title("Создание проекта")
def test_create_project_positive(api: YougileApi) -> None:
    title="AutotestNEW_project"
    with allure.step("Отправить запрос на создание проекта"):
        resp = api.create_project(title)
        project_id = resp.json()["id"]

    with allure.step("Проверить статус-код и наличие id в ответе"):
        assert resp.status_code == 201
        assert "id" in resp.json()

    with allure.step("Очищаем данные"):
        resp = api.delete_project(project_id)
        assert resp.status_code == 200

@pytest.mark.api
@allure.story("Проекты")
@allure.title("Создание проекта без авторизации")
def test_create_project_negative(api: YougileApi) -> None:
    title="AutotestNEW_project"
    with allure.step("Отправить запрос на создание проекта"):
        resp = api.create_project_noauth(title)

    with allure.step("Проверить статус-код и наличие id в ответе"):
        assert resp.status_code == 401

@pytest.mark.api
@allure.story("Проекты")
@allure.title("Получение проекта по ID")
def test_get_project_positive(api: YougileApi) -> None:
    title="AutotestGET_project"
    with allure.step("Отправить запрос на получение проекта по id"):
        resp = api.create_project(title)
        project_id = resp.json()["id"]

    with allure.step("Проверить статус-код и наличие id в ответе"):
        assert resp.status_code == 201
        assert "id" in resp.json()

    with allure.step("Получение проекта по id"):
        resp = api.get_project(project_id)

    with allure.step("Проверить статус-код и id проекта"):
        assert resp.status_code == 200
        assert resp.json()["title"] == title

    with allure.step("Очищаем данные"):
        resp = api.delete_project(project_id)
        assert resp.status_code == 200

@pytest.mark.api
@allure.story("Проекты")
@allure.title("Изменение названия проекта")
def test_update_project_positive(api: YougileApi) -> None:
    old_title = "AutotestPUT_project_old"
    new_title = "AutotestPUT_project_new"

    with allure.step("Создать проект с исходным названием"):
        resp = api.create_project(old_title)
        assert resp.status_code == 201
        project_id = resp.json()["id"]

    with allure.step("Отправить запрос на изменение названия проекта"):
        resp = api.update_project(project_id, new_title)

    with allure.step("Проверить статус-код ответа"):
        assert resp.status_code == 200

    with allure.step("Проверить, что название изменилось, через GET-запрос"):
        resp = api.get_project(project_id)
        assert resp.status_code == 200
        assert resp.json()["title"] == new_title

    with allure.step("Очищаем данные"):
        resp = api.delete_project(project_id)
        assert resp.status_code == 200

@pytest.mark.api
@allure.story("Проекты")
@allure.title("Изменение названия проекта на пустое значение")
def test_update_project_negative_empty_title(api: YougileApi) -> None:
    original_title = "AutotestNegative_project"
    empty_title = ""

    with allure.step("Создать проект с исходным названием"):
        resp = api.create_project(original_title)
        assert resp.status_code == 201
        project_id = resp.json()["id"]

    with allure.step("Отправить запрос на изменение названия на пустое"):
        resp = api.update_project(project_id, empty_title)

    with allure.step("Проверить, что сервер отклонил запрос"):
        assert resp.status_code == 400

    with allure.step("Проверить, что название не изменилось, через GET-запрос"):
        resp = api.get_project(project_id)
        assert resp.status_code == 200
        assert resp.json()["title"] == original_title

    with allure.step("Очищаем данные"):
        resp = api.delete_project(project_id)
        assert resp.status_code == 200



















