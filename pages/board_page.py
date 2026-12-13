from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.keys import Keys


class BoardPage:
    # Контейнер всех колонок (список колонок)
    COLUMNS = (By.CSS_SELECTOR, ".task-list > div.task-group-container")


    ADD_TASK_BUTTON = (
        By.XPATH,
        "//div[@data-testid='link-button-new']"
        "[.//span[contains(text(),'Добавить задачу')]]",
    )
    TASK_TITLE_INPUT = (
        By.CSS_SELECTOR, "[data-testid='board-task-input-name']"
    )

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def _get_columns(self):
        """Ждёт появления колонок на доске."""
        return self.wait.until(
            EC.presence_of_all_elements_located(self.COLUMNS),
            message="Не найдены колонки доски (.task-list > div.task-group-container)"
        )

    def _click(self, locator):
        """
        Дожидается кликабельности элемента и кликает по нему через
        JavaScript. Обычный клик Selenium иногда перехватывается
        оверлеем модалки, который на долю секунды оказывается поверх
        элемента во время анимации появления — JS-клик эту гонку
        анимаций обходит.

        :param locator: локатор элемента (By, значение)
        :return: найденный элемент
        """
        element = self.wait.until(EC.element_to_be_clickable(locator))
        self.driver.execute_script("arguments[0].click();", element)
        return element

    def click_add_task(self) -> None:
        """Нажимает кнопку добавления задачи в первой колонке."""
        self._click(self.ADD_TASK_BUTTON)

    def add_task(self, title: str) -> None:
        """
        Открывает форму добавления задачи, вводит название
        и подтверждает создание нажатием Enter.

        :param title: название новой задачи
        """
        self.click_add_task()
        task_input = self.wait.until(
            EC.visibility_of_element_located(self.TASK_TITLE_INPUT)
        )
        task_input.send_keys(title)
        task_input.send_keys(Keys.ENTER)
        task_input.send_keys(Keys.ESCAPE)
        self.wait.until(
            EC.invisibility_of_element_located(self.TASK_TITLE_INPUT)
        )

    def task_exists_in_column(self, column_index: int, title: str) -> bool:
        """Проверяет, есть ли задача с таким названием в колонке."""
        columns = self._get_columns()
        if column_index >= len(columns):
            return False

        column = columns[column_index]
        # Ищем элементы задач (обычно это div с текстом или span внутри карточки)
        # В YouGile название задачи часто лежит в span с классом, содержащим 'task-title' или просто в textContent
        tasks = column.find_elements(By.XPATH,
                                     ".//span[contains(@class, 'task-title')] | .//div[contains(@class, 'task-title')] | .//span[contains(text(), '" + title + "')]")

        for task in tasks:
            if title in task.text:
                return True
        return False
