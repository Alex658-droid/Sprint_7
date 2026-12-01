import allure
import pytest

from data import ERROR_COURIER_NOT_ENOUGH_DATA, ERROR_LOGIN_ALREADY_USED
from methods.courier_methods import CourierMethods


@allure.feature("Курьер")
@allure.story("Создание курьера")
class TestCreateCourier:
    @allure.title("Курьера можно создать")
    def test_create_courier_success(self, courier_data):
        courier = CourierMethods()
        payload = {
            "login": courier_data["login"],
            "password": courier_data["password"],
            "firstName": courier_data["first_name"],
        }
        with allure.step("Создать курьера с валидными данными"):
            response = courier.create_courier(payload)
        with allure.step("Проверить код ответа 201 и тело ok: true"):
            assert response.status_code == 201
            assert response.json() == {"ok": True}

    @allure.title("Нельзя создать двух одинаковых курьеров")
    def test_create_duplicate_courier(self, courier_data):
        courier = CourierMethods()
        payload = {
            "login": courier_data["login"],
            "password": courier_data["password"],
            "firstName": courier_data["first_name"],
        }
        with allure.step("Создать курьера первый раз"):
            assert courier.create_courier(payload).status_code == 201
        with allure.step("Создать курьера с тем же логином второй раз"):
            response = courier.create_courier(payload)
        with allure.step("Проверить код ответа 409 и текст ошибки"):
            assert response.status_code == 409
            assert response.json()["message"] == ERROR_LOGIN_ALREADY_USED

    @allure.title("Нельзя создать курьера без поля «{field}»")
    @pytest.mark.parametrize("field", ["login", "password"])
    def test_create_courier_missing_required_field(self, courier_data, field):
        courier = CourierMethods()
        payload = {
            "login": courier_data["login"],
            "password": courier_data["password"],
            "firstName": courier_data["first_name"],
        }
        del payload[field]
        with allure.step(f"Отправить запрос без поля «{field}»"):
            response = courier.create_courier(payload)
        with allure.step("Проверить код ответа 400 и текст ошибки"):
            assert response.status_code == 400
            assert response.json()["message"] == ERROR_COURIER_NOT_ENOUGH_DATA

    @allure.title("Стенд создаёт курьера без поля firstName (дефект документации)")
    def test_create_courier_without_first_name(self, courier_data):
        courier = CourierMethods()
        payload = {
            "login": courier_data["login"],
            "password": courier_data["password"],
        }
        with allure.step("Отправить запрос без поля firstName"):
            response = courier.create_courier(payload)
        with allure.step("Проверить, что стенд вернул 201, вопреки документации"):
            assert response.status_code == 201
            assert response.json() == {"ok": True}
        with allure.step("Удалить созданного курьера"):
            courier.delete_courier_by_credentials(payload["login"], payload["password"])