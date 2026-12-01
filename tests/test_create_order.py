import allure
import pytest

from data import COLOR_OPTIONS, ORDER_PAYLOAD
from methods.order_methods import OrderMethods


@pytest.fixture
def created_order_with_colors(request):
    """Создаёт заказ с цветами из параметра, возвращает ответ и отменяет заказ после теста.

    Teardown выполняется даже при упавшем assert, поэтому try/finally в тесте не нужен.
    """
    orders = OrderMethods()
    payload = {**ORDER_PAYLOAD, **request.param}
    response = orders.create_order(payload)
    track = response.json()["track"]
    yield response
    orders.cancel_order(track)


@allure.feature("Заказ")
@allure.story("Создание заказа")
class TestCreateOrder:
    @allure.title("Заказ создаётся, в теле есть track")
    @pytest.mark.parametrize(
        "created_order_with_colors",
        COLOR_OPTIONS,
        indirect=True,
        ids=["BLACK", "GREY", "BLACK+GREY", "без цвета"],
    )
    def test_create_order_with_colors(self, created_order_with_colors):
        with allure.step("Проверить код ответа 201 и наличие track в теле"):
            assert created_order_with_colors.status_code == 201
            assert created_order_with_colors.json().get("track")