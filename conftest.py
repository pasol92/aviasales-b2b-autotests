import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options


@pytest.fixture(scope="function")
def browser():
    # Настройки для Chrome
    options = Options()
    options.add_argument("--window-size=1920,1080")

    # Инициализация драйвера
    driver = webdriver.Chrome(options=options)
    driver.implicitly_wait(5)  # Неявное ожидание элементов
    yield driver  # Передаем драйвер в тест

    # Закрываем браузер после завершения теста
    driver.quit()
