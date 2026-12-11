# Diplom
Описание проекта

*Краткое описание проекта -* это российская [система управления проектами и задачами](https://ru.yougile.com/), совмещенная с корпоративным мессенджером и простыми инструментами CRM.  

Для дипломной работы выбрана Система для управления проектами ru.Yougile.com.

Приложение имеет веб-интерфейс (https://ru.yougile.com) и открытый REST API (https://ru.yougile.com/api-v2), что позволяет тестировать как через UI, так и через API.

## Как запустить тесты

1. **Установка зависимостей:**
   ```bash
   pip install -r requirements.txt
   ```

2. **Запуск тестов:**
   - **Все тесты:**
     ```bash
     pytest --alluredir=allure-results
     ```
   - **Только API-тесты:**
     ```bash
     pytest -m api --alluredir=allure-results
     ```
   - **Только UI-тесты:**
     ```bash
     pytest -m ui --alluredir=allure-results
     ```

3. **Просмотр отчета Allure:**
   ```bash
   allure serve allure-results
   ```
Отчет откроется автоматически в браузере

## Технологический стек
- **Python** (pytest)
- **Selenium WebDriver**
- **Requests**
- **Allure Report**

- Cсылка на финальный проект по ручному тестированию:

