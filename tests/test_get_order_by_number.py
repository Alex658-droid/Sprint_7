import allure

from data import ERROR_NOT_ENOUGH_DATA_FOR_SEARCH, ERROR_ORDER_TRACK_NOT_FOUND
from methods.order_methods import OrderMethods


@allure.feature("Заказ")
@allure.story("Получение заказа по номеру")
class TestGetOrderByNumber:
    @allure.title("По трек-номеру возвращается объект с заказом")
    def test_get_order_by_track_success(self, created_order):
        orders = OrderMethods()
        with allure.step("Получить заказ по трек-номеру"):
            response = orders.get_order_by_number(created_order)
        with allure.step("Проверить код ответа 200 и объект заказа в теле"):
            assert response.status_code == 200
            order = response.json().get("order")
            assert isinstance(order, dict) and order.get("id")

    @allure.title("Запрос без номера заказа возвращает ошибку")
    def test_get_order_without_number(self):
        orders = OrderMethods()
        with allure.step("Запросить заказ без трек-номера"):
            response = orders.get_order_by_number()
        with allure.step("Проверить код ответа 400 и текст ошибки"):
            assert response.status_code == 400
            assert response.json()["message"] == ERROR_NOT_ENOUGH_DATA_FOR_SEARCH

    @allure.title("Запрос с несуществующим заказом возвращает ошибку")
    def test_get_order_nonexistent_track(self):
        orders = OrderMethods()
        with allure.step("Запросить заказ с несуществующим трек-номером"):
            response = orders.get_order_by_number(999999)
        with allure.step("Проверить код ответа 404 и текст ошибки"):
            assert response.status_code == 404
            assert response.json()["message"] == ERROR_ORDER_TRACK_NOT_FOUND