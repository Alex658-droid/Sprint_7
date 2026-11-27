import allure
import pytest

from data import ORDER_PAYLOAD, COLOR_OPTIONS
from methods.order_methods import OrderMethods


@allure.feature("Заказ")
@allure.story("Создание заказа")
class TestCreateOrder:
    @allure.title("Заказ создаётся с цветами: {colors}")
    @pytest.mark.parametrize("colors", COLOR_OPTIONS)
    def test_create_order_with_colors(self, colors):
        orders = OrderMethods()
        payload = {**ORDER_PAYLOAD}
        if colors is not None:
            payload["color"] = colors
        try:
            with allure.step("Создать заказ"):
                response = orders.create_order(payload)
            with allure.step("Проверить код ответа 201 и наличие track в теле"):
                assert response.status_code == 201
                assert response.json().get("track")
        finally:
            with allure.step("Удалить тестовый заказ"):
                orders.cancel_order(response.json()["track"])