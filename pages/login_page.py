import allure
from selenium.webdriver.common.by import By
from pages.base_page import BasePage
from data.config import Config
import time


class LoginPage(BasePage):
    EMAIL_INPUT = (By.CSS_SELECTOR, "input[name='email']")
    PASSWORD_INPUT = (By.CSS_SELECTOR, "input[name='password']")
    SUBMIT_BUTTON = (By.CSS_SELECTOR, "button[data-test-id='button']")

    def __init__(self, driver):
        super().__init__(driver)
        self.url = Config.UI_URL

    @allure.step("Открываем страницу /panel")
    def open_panel(self):
        self.open(self.url)
        time.sleep(2)

    @allure.step("Вводим логин и пароль")
    def login(self, email, password):
        self.enter_text(self.EMAIL_INPUT, email)
        self.enter_text(self.PASSWORD_INPUT, password)
        self.click_element(self.SUBMIT_BUTTON)
