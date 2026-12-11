import requests

from typing import Optional


class YougileApi:
    """Клиент для API Yougile."""

    def __init__(self, base_url: str, token: str) -> None:
        """
        Инициализирует клиента API.

        :param base_url:
        :param token: токен авторизации (Bearer)
        """
        self.base_url = base_url
        self.headers = {"Authorization": f"Bearer {token}"}

    def create_project(
            self, title: Optional[str] = None
    ) -> requests.Response:
        """
        Создаёт проект.

        :param title: название проекта
        :return: объект ответа requests
        """
        body = {}
        if title is not None:
            body["title"] = title
        return requests.post(
            f"{self.base_url}/projects", json=body, headers=self.headers
        )

    def get_project(self, project_id: str) -> requests.Response:
        """
        Получает проект по ID.

        :param project_id: идентификатор проекта
        :return: объект ответа requests
        """
        return requests.get(
            f"{self.base_url}/projects/{project_id}", headers=self.headers
        )


    def create_project_noauth(
            self, title: Optional[str] = None
    ) -> requests.Response:
        """
        Создаёт проект без авторизации.

        :param title: название проекта
        :return: объект ответа requests
        """
        body = {}
        if title is not None:
            body["title"] = title
        return requests.post(
            f"{self.base_url}/projects", json=body
        )


    def update_project(
            self, project_id: str, title: Optional[str] = None
    ) -> requests.Response:
        """
        изменяет название проекта.

        :param project_id: идентификатор проекта
        :param title: новое название проекта
        :return: объект ответа requests
        """
        body = {}
        if title is not None:
            body["title"] = title
        return requests.put(
            f"{self.base_url}/projects/{project_id}",
            json=body,
            headers=self.headers,
        )

    def delete_project(
            self, project_id: str
    ) -> requests.Response:
        """
        Удаляет проект по ID.

        :param project_id: идентификатор проекта
        :return: объект ответа requests
        """
        body = {"deleted": True}

        return requests.put(
            f"{self.base_url}/projects/{project_id}",
            json=body,
            headers=self.headers,
        )

