from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class BoardPage:
    # Контейнер всех колонок (список колонок)
    COLUMNS = (By.CSS_SELECTOR, ".task-list > div.task-group-container")

    # Кнопка "+ Добавить задачу" внутри конкретной колонки
    ADD_TASK_BTN = (By.XPATH,
                    ".//span[contains(text(), 'Добавить задачу')] | .//div[contains(text(), 'Добавить задачу')]")

    # Поле ввода, которое появляется ПОСЛЕ клика по кнопке
    TASK_INPUT = (By.CSS_SELECTOR,
                  "input[placeholder*='задачу'], input[placeholder*='карточку'], [contenteditable='true']")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def _get_columns(self):
        """Ждёт появления колонок на доске."""
        return self.wait.until(
            EC.presence_of_all_elements_located(self.COLUMNS),
            message="Не найдены колонки доски (.task-list > div.task-group-container)"
        )

    def create_task(self, column_index: int, title: str):
        """
        1. Находит колонку.
        2. Кликает по кнопке '+ Добавить задачу'.
        3. Ждёт появления инпута.
        4. Вводит название и нажимает Enter.
        """
        columns = self._get_columns()

        if column_index >= len(columns):
            raise IndexError(
                f"Колонка {column_index} не найдена. Доступно колонок: {len(columns)}"
            )

        column = columns[column_index]

        # 1. Ищем и кликаем кнопку "+ Добавить задачу" внутри этой колонки
        btn = self.wait.until(
            lambda d: column.find_elements(*self.ADD_TASK_BTN),
            message=f"Кнопка 'Добавить задачу' не найдена в колонке {column_index}"
        )
        btn.click()

        # 2. Ждём появления поля ввода (оно рендерится динамически после клика)
        input_field = self.wait.until(
            lambda d: column.find_elements(*self.TASK_INPUT),
            message="Поле ввода задачи не появилось после клика на кнопку"
        )

        # 3. Вводим текст
        input_field.clear()
        input_field.send_keys(title)
        input_field.send_keys("\n")  # Эмулируем нажатие Enter для сохранения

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