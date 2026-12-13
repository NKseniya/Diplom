from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.keys import Keys


class BoardPage:
    # Контейнер всех колонок (список колонок)
    COLUMNS = (By.CSS_SELECTOR, ".task-list > div.task-group-container")

    # Кнопка "+ Добавить задачу" внутри конкретной колонки
    ADD_TASK_BTN = (By.XPATH,
                    ".//span[contains(text(), 'Добавить задачу')] | "
                    ".//div[contains(text(), 'Добавить задачу')]")

    # Поле ввода, которое появляется ПОСЛЕ клика по кнопке
    TASK_INPUT = (By.CSS_SELECTOR,
                  "input[placeholder*='задачу'], input[placeholder*='карточку'], "
                  "[contenteditable='true']")

    # Кнопка добавления задачи на уровне доски (по data-testid)
    ADD_TASK_BUTTON = (By.XPATH,
                       "//div[@data-testid='link-button-new']"
                       "[.//span[contains(text(),'Добавить задачу')]]")

    # Поле ввода названия задачи (по data-testid)
    TASK_TITLE_INPUT = (By.CSS_SELECTOR, "[data-testid='board-task-input-name']")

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
        JavaScript. Обычный клик Selenium иногда перехватывается оверлеем
        модального окна, который на долю секунды оказывается поверх элемента
        во время анимации появления — JS-клик эту гонку анимаций обходит.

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

        # Ждём не исчезновения инпута, а появления задачи в первой колонке:
        # YouGile оставляет поле ввода в DOM после создания задачи.
        self.wait.until(
            lambda d: self.task_exists_in_column(0, title),
            message=f"Задача '{title}' не появилась в первой колонке после Enter"
        )
    def ad_task(self, title: str) -> None:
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
        self.wait.until(
            EC.invisibility_of_element_located(self.TASK_TITLE_INPUT)
        )

    def create_task(self, column_index: int, title: str) -> None:
        """
        Создаёт задачу в конкретной колонке: кликает по кнопке
        '+ Добавить задачу' внутри этой колонки, ждёт появления поля ввода,
        вводит название и подтверждает нажатием Enter.

        :param column_index: индекс колонки (0 — первая слева)
        :param title: название новой задачи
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
        )[0]
        btn.click()

        # 2. Ждём появления поля ввода (рендерится динамически после клика)
        input_field = self.wait.until(
            lambda d: column.find_elements(*self.TASK_INPUT),
            message="Поле ввода задачи не появилось после клика на кнопку"
        )[0]

        # 3. Вводим текст и сохраняем
        input_field.clear()
        input_field.send_keys(title)
        input_field.send_keys("\n")

    def task_exists_in_column(self, column_index: int, title: str) -> bool:
        """Проверяет, есть ли задача с таким названием в колонке."""
        columns = self._get_columns()
        if column_index >= len(columns):
            return False

        column = columns[column_index]
        # Название задачи в YouGile обычно лежит в span/div с классом,
        # содержащим 'task-title', либо просто в тексте элемента
        tasks = column.find_elements(
            By.XPATH,
            ".//span[contains(@class, 'task-title')] | "
            ".//div[contains(@class, 'task-title')] | "
            f".//span[contains(text(), '{title}')]"
        )

        for task in tasks:
            if title in task.text:
                return True
        return False