from selenium.webdriver.common.by import By
from .base_page import BasePage
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.remote.webelement import WebElement


class ProjectPage(BasePage):
    ADD_PROJECT_LINK = (
        By.XPATH, "//span[contains(text(),'Добавить проект')]"
    )
    ADD_PROJECT_CARD = (
        By.CSS_SELECTOR, "[data-testid='add-project-card']"
    )
    PROJECT_WITH_TASKS_OPTION = (
        By.CSS_SELECTOR,
        "[data-testid='menu-item-add-default-project']",
    )
    PROJECT_TITLE_INPUT = (
        By.CSS_SELECTOR,
        "input[placeholder='Введите название проекта…']",
    )
    SUBMIT_PROJECT_BUTTON = (
        By.XPATH,
        "//div[@role='button']"
        "[.//div[contains(text(),'Добавить проект с задачами')]]",
    )
    PROJECT_NAME_HEADER = (
        By.CSS_SELECTOR, "[data-testid='project-name-upper-panel']"
    )

    def create_project(self, title: str) -> None:
        """
        Создаёт новый проект с задачами по указанному названию.

        :param title: Название нового проекта
        """
        self.click_with_wait(self.ADD_PROJECT_LINK)
        self.click_with_wait(self.ADD_PROJECT_CARD)
        self.click_with_wait(self.PROJECT_WITH_TASKS_OPTION)
        title_input = self.wait.until(
            EC.visibility_of_element_located(self.PROJECT_TITLE_INPUT)
        )
        title_input.send_keys(title)
        self.click_with_wait(self.SUBMIT_PROJECT_BUTTON)

    def click_with_wait(self, locator) -> WebElement:
        """
        Клик по локатору с ожиданием кликабельности элемента
        :param locator: локатор элемента (By, значение)
        :return: найденный элемент
        """
        element = self.wait.until(EC.element_to_be_clickable(locator))
        self.driver.execute_script("arguments[0].click();", element)
        return element

    def get_current_project_name(self) -> str:
        """
        Возвращает название проекта из шапки страницы, на которую

        :return: название текущего открытого проекта
        """
        header = self.wait.until(
            EC.visibility_of_element_located(self.PROJECT_NAME_HEADER)
        )
        return header.text

    def is_button_active(self) -> bool:
        """
        Проверяет активна ли кнопка создания проекта.
        Возвращает True, если кнопка активна, и False, если она неактивна (disabled).
        """
        field_alert = self.wait.until(
            EC.visibility_of_element_located(self.SUBMIT_PROJECT_BUTTON)
        )
        class_attribute = field_alert.get_attribute("class")

        # Кнопка активна, если в классе НЕТ слова "disable"
        return "disable" not in class_attribute

    def create_project_nosubmit(self, title: str) -> None:
        """
        Заполняет название проекта.

        :param title: Название нового проекта
        """
        self.click_with_wait(self.ADD_PROJECT_LINK)
        self.click_with_wait(self.ADD_PROJECT_CARD)
        self.click_with_wait(self.PROJECT_WITH_TASKS_OPTION)
        title_input = self.wait.until(
            EC.visibility_of_element_located(self.PROJECT_TITLE_INPUT)
        )
        title_input.send_keys(title)


def create_project(project_title):
    return None


def add_task(task_title):
    return None


def get_task_titles(self) -> list[str]:
    """Возвращает список названий всех задач на доске (пустой список, если задач нет)."""
    titles = []
    try:
        columns = self.wait.until(
            EC.presence_of_all_elements_located(self.COLUMNS),
            message="Колонки не найдены — возможно, доска не открылась"
        )
    except TimeoutException:
        return titles  # нет колонок — нет задач, это валидный пустой список

    for column in columns:
        for task in column.find_elements(By.XPATH, ".//*[contains(@class, 'task-name')] | .//span"):
            text = task.text.strip()
            if text:
                titles.append(text)
    return titles