import allure
import pytest
import requests

from methods.courier_methods import CourierMethods


@allure.feature("Курьер")
@allure.story("Логин курьера")
class TestLoginCourier:
    @allure.title("Курьер может авторизоваться и получить id")
    def test_login_success(self, registered_courier):
        courier = CourierMethods()
        with allure.step("Авторизоваться под созданным курьером"):
            response = courier.login_courier(
                {"login": registered_courier["login"], "password": registered_courier["password"]}
            )
        with allure.step("Проверить код ответа 200 и наличие id в теле"):
            assert response.status_code == 200
            assert response.json().get("id")

    @allure.title("Ошибка при авторизации без поля «{field}»")
    @pytest.mark.parametrize("field", ["login"])
    def test_login_missing_field(self, registered_courier, field):
        courier = CourierMethods()
        payload = {"login": registered_courier["login"], "password": registered_courier["password"]}
        del payload[field]
        with allure.step(f"Авторизоваться без поля «{field}»"):
            response = courier.login_courier(payload)
        with allure.step("Проверить код ответа 400 и сообщение об ошибке"):
            assert response.status_code == 400
            assert response.json().get("message")

    @allure.title("Логин без поля password приводит к зависанию ручки (дефект)")
    def test_login_without_password_hangs(self, registered_courier):
        courier = CourierMethods()
        with allure.step("Авторизоваться без поля password"):
            try:
                response = courier.login_courier({"login": registered_courier["login"]})
            except requests.exceptions.ReadTimeout:
                with allure.step("Ручка не ответила за 3 попытки по 15 секунд — дефект подтверждён"):
                    assert True
                return
        with allure.step("Проверить, что вместо ошибки 400 вернулась 504 — дефект подтверждён"):
            assert response.status_code == 504

    @allure.title("Ошибка при неверном пароле")
    def test_login_wrong_password(self, registered_courier):
        courier = CourierMethods()
        with allure.step("Авторизоваться с неверным паролем"):
            response = courier.login_courier(
                {"login": registered_courier["login"], "password": "wrong_password"}
            )
        with allure.step("Проверить код ответа 404 и сообщение об ошибке"):
            assert response.status_code == 404
            assert response.json().get("message")

    @allure.title("Ошибка при авторизации под несуществующим пользователем")
    def test_login_nonexistent_user(self, courier_data):
        courier = CourierMethods()
        with allure.step("Авторизоваться под несуществующим логином"):
            response = courier.login_courier(
                {"login": courier_data["login"], "password": courier_data["password"]}
            )
        with allure.step("Проверить код ответа 404 и сообщение об ошибке"):
            assert response.status_code == 404
            assert response.json().get("message")