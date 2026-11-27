import allure

from data import ORDER_PAYLOAD
from methods.courier_methods import CourierMethods
from methods.order_methods import OrderMethods


@allure.feature("Заказ")
@allure.story("Принятие заказа")
class TestAcceptOrder:
    @allure.title("Курьер может принять заказ — возвращается ok: true")
    def test_accept_order_success(self, registered_courier, created_order):
        courier = CourierMethods()
        orders = OrderMethods()
        with allure.step("Получить id заказа по трек-номеру"):
            order_id = orders.get_order_by_number(created_order).json()["order"]["id"]
        with allure.step("Принять заказ курьером"):
            response = orders.accept_order(order_id, courier_id=registered_courier["id"])
        with allure.step("Проверить код ответа 200 и тело ok: true"):
            assert response.status_code == 200
            assert response.json() == {"ok": True}

    @allure.title("Ошибка, если не передан id курьера")
    def test_accept_order_without_courier_id(self, created_order):
        orders = OrderMethods()
        with allure.step("Получить id заказа по трек-номеру"):
            order_id = orders.get_order_by_number(created_order).json()["order"]["id"]
        with allure.step("Принять заказ без id курьера"):
            response = orders.accept_order(order_id)
        with allure.step("Проверить код ответа 400 и сообщение об ошибке"):
            assert response.status_code == 400
            assert response.json().get("message")

    @allure.title("Ошибка при несуществующем id курьера")
    def test_accept_order_wrong_courier_id(self, created_order):
        orders = OrderMethods()
        with allure.step("Получить id заказа по трек-номеру"):
            order_id = orders.get_order_by_number(created_order).json()["order"]["id"]
        with allure.step("Принять заказ несуществующим курьером"):
            response = orders.accept_order(order_id, courier_id=999999)
        with allure.step("Проверить код ответа 404 и сообщение об ошибке"):
            assert response.status_code == 404
            assert response.json().get("message")

    @allure.title("Ошибка при неверном id заказа")
    def test_accept_order_wrong_order_id(self, registered_courier):
        orders = OrderMethods()
        with allure.step("Принять заказ с несуществующим id"):
            response = orders.accept_order(999999, courier_id=registered_courier["id"])
        with allure.step("Проверить код ответа 404 и сообщение об ошибке"):
            assert response.status_code == 404
            assert response.json().get("message")