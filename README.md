Автоматизация тестирования платформы Aviasales B2B
Данный проект является финальной аттестационной работой. В нем реализована автоматизация критически важных сценариев (UI и API) для личного кабинета партнера Aviasales B2B.

🔗 Ссылки на документацию
https://op92.yonote.ru/share/9bc9606f-e86c-414e-bda2-4291adb4a61f

🛠 Стек технологий
Язык: Python 3.14+
Тестовый фреймворк: Pytest
UI Автоматизация: Selenium WebDriver (Chrome)
API Автоматизация: Requests
Отчетность: Allure Reports
Архитектура: Page Object Model (POM)

📁 Структура проекта
data/ — конфигурация (config.py) и учетные данные.
pages/ — Page Objects (логика взаимодействия со страницами).
tests/ — наборы тестов:
test_api.py — 5 тестов для работы с API сотрудников (создание, чтение, обновление, удаление).
test_ui.py — 5 тестов для интерфейса (авторизация и валидация формы поиска).

🚀 Запуск проекта
1. Клонировать репозиторий

Bash
git clone [ссылка_на_твой_репозиторий]
cd aviasales-b2b-autotests

2. Настроить окружение

Bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt

3. Запуск тестов

Все тесты сразу: pytest
Только UI тесты: pytest -m ui
Только API тесты: pytest -m api

4. Генерация отчета Allure

Bash
pytest --alluredir=allure-results
allure serve allure-results

⚠️ Важное примечание
Тест test_special_chars_in_city_input в наборе UI заведомо падает. Это сделано специально для демонстрации обнаруженного в ходе ручного тестирования бага: система некорректно обрабатывает спецсимволы в поле ввода города.