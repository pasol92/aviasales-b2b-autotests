import allure
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException


class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10, poll_frequency=1)

    @allure.step("Открываем URL: {url}")
    def open(self, url: str):
        self.driver.get(url)

    @allure.step("Ищем элемент по локатору: {locator}")
    def find_element(self, locator: tuple):
        try:
            return self.wait.until(EC.presence_of_element_located(locator))
        except TimeoutException:
            raise AssertionError(f"Элемент {locator} не найден на странице")

    @allure.step("Кликаем по элементу: {locator}")
    def click_element(self, locator: tuple):
        element = self.wait.until(EC.element_to_be_clickable(locator))
        element.click()

    @allure.step("Вводим текст '{text}' в поле {locator}")
    def enter_text(self, locator: tuple, text: str):
        element = self.find_element(locator)
        element.clear()
        element.send_keys(text)
