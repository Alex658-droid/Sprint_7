import allure

import requests
from data import BASE_URL
from methods.base_http import request_with_retry
from methods.generators import generate_courier_data


class CourierMethods:

    @allure.step("Создать курьера")
    def create_courier(self, payload):
        return request_with_retry("POST", f"{BASE_URL}/api/v1/courier", data=payload)

    @allure.step("Зарегистрировать нового курьера и вернуть его данные")
    def register_new_courier(self):
        """Регистрирует курьера и возвращает [login, password, firstName] либо []."""
        payload = generate_courier_data()
        response = self.create_courier(payload)
        if response.status_code == 201:
            return [payload["login"], payload["password"], payload["firstName"]]
        return []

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

    @allure.step("Удалить курьера по логину и паролю")
    def delete_courier_by_credentials(self, login, password):
        """Находит курьера по учётным данным и удаляет его, если он существует.

        Ошибки сети здесь не пробрасываются: это teardown-очистка,
        сбой удаления не должен влиять на результат теста.
        """
        try:
            courier_id = self.get_courier_id(login, password)
            if courier_id is not None:
                self.delete_courier(courier_id)
        except requests.exceptions.RequestException:
            pass