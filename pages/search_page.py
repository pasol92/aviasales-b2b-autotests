import allure
from selenium.webdriver.common.by import By
from pages.base_page import BasePage
from data.config import Config


class SearchPage(BasePage):
    CITY_FROM_INPUT = (By.CSS_SELECTOR, "input[placeholder='Откуда']")
    CITY_TO_INPUT = (By.CSS_SELECTOR, "input[placeholder='Куда']")
    SEARCH_BUTTON = (By.CSS_SELECTOR, "button[type='submit']")
    ERROR_MESSAGE = (By.CSS_SELECTOR, ".error-message")

    def __init__(self, driver):
        super().__init__(driver)
        self.url = Config.UI_URL

    @allure.step("Открываем главную страницу поиска")
    def open_search_page(self):
        self.open(self.url)

    @allure.step("Заполняем поле отправления: {city}")
    def set_city_from(self, city: str):
        self.enter_text(self.CITY_FROM_INPUT, city)

    @allure.step("Получаем текущее значение из поля отправления")
    def get_city_from_value(self) -> str:
        element = self.find_element(self.CITY_FROM_INPUT)
        return element.get_attribute("value")

    @allure.step("Проверяем наличие сообщения об ошибке")
    def is_error_message_visible(self) -> bool:
        try:
            self.find_element(self.ERROR_MESSAGE)
            return True
        except AssertionError:
            return False
