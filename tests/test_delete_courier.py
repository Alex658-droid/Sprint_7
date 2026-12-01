import allure

from data import ERROR_COURIER_NOT_FOUND, ERROR_DELETE_WITHOUT_ID
from methods.courier_methods import CourierMethods


@allure.feature("Курьер")
@allure.story("Удаление курьера")
class TestDeleteCourier:
    @allure.title("Курьера можно удалить — возвращается ok: true")
    def test_delete_courier_success(self, registered_courier):
        courier = CourierMethods()
        with allure.step("Удалить созданного курьера"):
            response = courier.delete_courier(registered_courier["id"])
        with allure.step("Проверить код ответа 200 и тело {ok: true}"):
            assert response.status_code == 200
            assert response.json() == {"ok": True}

    @allure.title("Удаление без id возвращает ошибку 404")
    def test_delete_courier_without_id(self):
        courier = CourierMethods()
        with allure.step("Отправить запрос на удаление без id"):
            response = courier.delete_courier()
        with allure.step("Проверить код ответа 404 и текст ошибки"):
            assert response.status_code == 404
            assert response.json()["message"] == ERROR_DELETE_WITHOUT_ID

    @allure.title("Удаление с несуществующим id возвращает ошибку 404")
    def test_delete_courier_nonexistent_id(self):
        courier = CourierMethods()
        with allure.step("Отправить запрос на удаление с несуществующим id"):
            response = courier.delete_courier(999999)
        with allure.step("Проверить код ответа 404 и текст ошибки"):
            assert response.status_code == 404
            assert response.json()["message"] == ERROR_COURIER_NOT_FOUND