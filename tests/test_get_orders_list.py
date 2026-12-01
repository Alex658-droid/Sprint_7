
import allure

from methods.order_methods import OrderMethods


@allure.feature("Заказ")
@allure.story("Список заказов")
class TestGetOrdersList:
    @allure.title("В теле ответа возвращается список заказов")
    def test_orders_list_returned(self):
        orders = OrderMethods()
        with allure.step("Запросить список заказов"):
            response = orders.get_orders_list()
        with allure.step("Проверить код ответа 200 и список заказов в теле"):
            assert response.status_code == 200
            body = response.json()
            assert isinstance(body.get("orders"), list)