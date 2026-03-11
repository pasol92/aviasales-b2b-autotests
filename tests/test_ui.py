import pytest
import allure
import time

from selenium.webdriver.chrome.webdriver import WebDriver
from pages.search_page import SearchPage
from pages.login_page import LoginPage
from data.config import Config


@pytest.mark.ui
@allure.epic("UI Тестирование Aviasales B2B")
class TestSearchUI:

    @allure.title("Успешная авторизация пользователя")
    def test_successful_login(self, browser: WebDriver):
        login_page = LoginPage(browser)
        login_page.open_panel()
        login_page.login(Config.LOGIN, Config.PASSWORD)
        time.sleep(3)
        assert "panel" in browser.current_url

    @allure.title("Воспроизведение бага: ввод спецсимволов")
    def test_special_chars_in_city_input(self, browser: WebDriver):
        login_page = LoginPage(browser)
        login_page.open_panel()
        login_page.login(Config.LOGIN, Config.PASSWORD)
        time.sleep(3)
        page = SearchPage(browser)
        with allure.step("Вводим спецсимволы в поле отправления"):
            page.set_city_from("@@@###")
        with allure.step("Проверяем, что появилось сообщение об ошибке"):
            assert page.is_error_message_visible() is True, "Нет сообщения"

    @allure.title("Успешный ввод корректного города")
    def test_valid_city_input(self, browser: WebDriver):
        login_page = LoginPage(browser)
        login_page.open_panel()
        login_page.login(Config.LOGIN, Config.PASSWORD)
        time.sleep(3)
        page = SearchPage(browser)
        city = "Москва"
        with allure.step(f"Вводим валидный город: {city}"):
            page.set_city_from(city)
        with allure.step("Проверяем, что город введен корректно"):
            assert page.get_city_from_value() == city

    @allure.title("Ввод цифр и латиницы в русскоязычном поиске")
    def test_invalid_city_input(self, browser: WebDriver):
        login_page = LoginPage(browser)
        login_page.open_panel()
        login_page.login(Config.LOGIN, Config.PASSWORD)
        time.sleep(3)
        page = SearchPage(browser)
        city = "London123"
        with allure.step(f"Вводим текст: {city}"):
            page.set_city_from(city)
        with allure.step("Проверяем, что текст сохранился в поле"):
            assert page.get_city_from_value() == city

    @allure.title("Ввод города в нижнем регистре")
    def test_lowercase_city_input(self, browser: WebDriver):
        login_page = LoginPage(browser)
        login_page.open_panel()
        login_page.login(Config.LOGIN, Config.PASSWORD)
        time.sleep(3)
        page = SearchPage(browser)
        city = "санкт-петербург"
        with allure.step(f"Вводим город с маленькой буквы: {city}"):
            page.set_city_from(city)
        with allure.step("Проверяем, что текст введен"):
            assert page.get_city_from_value() == city
