
import allure

from data import BASE_URL
from methods.base_http import request_with_retry


class CourierMethods:

    @allure.step("Создать курьера")
    def create_courier(self, payload):
        return request_with_retry("POST", f"{BASE_URL}/api/v1/courier", data=payload)

    @allure.step("Авторизоваться курьером")
    def login_courier(self, payload):
        return request_with_retry("POST", f"{BASE_URL}/api/v1/courier/login", data=payload)

    @allure.step("Получить id курьера по логину и паролю")
    def get_courier_id(self, login, password):
        response = self.login_courier({"login": login, "password": password})
        if response.status_code == 200:
            return response.json().get("id")
        return None

    @allure.step("Удалить курьера с id: {courier_id}")
    def delete_courier(self, courier_id=None):
        if courier_id is None:
            return request_with_retry("DELETE", f"{BASE_URL}/api/v1/courier/")
        return request_with_retry("DELETE", f"{BASE_URL}/api/v1/courier/{courier_id}")