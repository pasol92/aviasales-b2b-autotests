import pytest
import requests
import allure
from data.config import Config


@pytest.mark.api
@allure.epic("API Тестирование: Управление сотрудниками (Aviasales B2B)")
class TestEmployeesAPI:

    @classmethod
    def setup_class(cls):
        cls.base_url = Config.BASE_URL
        cls.company_id = "856d892a-54a5-4345-b95b-5949dd5ef2a3"
        cls.headers = {
            "Content-Type": "application/json",
            "Authorization": f"Token {Config.TOKEN}"
        }
        cls.created_user_id = None

    @allure.title("Запрос списка сотрудников")
    def test_get_employees_list(self):
        with allure.step("Отправляем GET запрос списка сотрудников"):
            response = requests.get(
                f"{self.base_url}/api/users",
                headers=self.headers,
                params={"current_company": self.company_id}
            )
        with allure.step("Проверяем статус-код 200 OK"):
            assert response.status_code == 200

    @allure.title("Добавление сотрудника")
    def test_create_employee(self):
        payload = {
            "email": "user1@example.com",
            "first_name": "Иван",
            "last_name": "Иванов",
            "first_name_latin": "Ivan",
            "last_name_latin": "Ivanov",
            "initials_name": "Отчество",
            "phone": "+79991234567",
            "gender": "male",
            "date_birth": "2000-11-24",
            "documents": [
                {
                    "type": "local_rf",
                    "number": "4500 000123",
                    "date_expire": "2030-11-24"
                }
            ],
            "timezone": "Africa/Abidjan",
            "options": {
                "allow_login": True,
                "buy_without_agreement": False
            }
        }
        with allure.step("Отправляем POST запрос на создание"):
            response = requests.post(
                f"{self.base_url}/api/users",
                headers=self.headers,
                params={"current_company": self.company_id},
                json=payload
            )
        with allure.step("Проверяем статус-код 201"):
            assert response.status_code == 201
            TestEmployeesAPI.created_user_id = response.json().get("id")

    @allure.title("Изменение данных сотрудника")
    def test_update_employee(self):
        if not TestEmployeesAPI.created_user_id:
            pytest.skip(
                "ID сотрудника не найден (возможно, тест создания упал)")

        payload = {
            "first_name_latin": "Oleg",
            "last_name_latin": "Pashchenko",
            "initials_name": "Глебович"
        }
        with allure.step("Отправляем PATCH запрос на изменение"):
            response = requests.patch(
                f"{self.base_url}/api/users/{
                    TestEmployeesAPI.created_user_id}",
                headers=self.headers,
                params={"current_company": self.company_id},
                json=payload
            )
        with allure.step("Проверяем статус-код 200 OK"):
            assert response.status_code == 200

    @allure.title("Удаление данных о сотруднике")
    def test_delete_employee(self):
        if not TestEmployeesAPI.created_user_id:
            pytest.skip("ID сотрудника не найден")

        with allure.step("Отправляем DELETE запрос"):
            response = requests.delete(
                f"{self.base_url}/api/users/{
                    TestEmployeesAPI.created_user_id}",
                headers=self.headers,
                params={"current_company": self.company_id}
            )
        with allure.step("Проверяем статус-код 204"):
            assert response.status_code == 204

    @allure.title("Негативный: Запрос списка сотрудников без токена")
    def test_get_employees_without_token(self):
        with allure.step("Отправляем GET запрос без заголовка Authorization"):
            # Отправляем запрос вообще без заголовков
            response = requests.get(
                f"{self.base_url}/api/users",
                params={"current_company": self.company_id}
            )
        with allure.step("Проверяем статус-код 401 Unauthorized"):
            assert response.status_code == 401
