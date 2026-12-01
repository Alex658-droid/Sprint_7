import pytest

from data import ORDER_PAYLOAD
from methods.courier_methods import CourierMethods
from methods.generators import generate_courier_data
from methods.order_methods import OrderMethods


@pytest.fixture
def courier_data():
    """Генерирует уникальные данные курьера и удаляет его после теста, если он создался."""
    courier = CourierMethods()
    payload = generate_courier_data()
    data = {
        "login": payload["login"],
        "password": payload["password"],
        "first_name": payload["firstName"],
    }
    yield data
    courier.delete_courier_by_credentials(data["login"], data["password"])


@pytest.fixture
def registered_courier(courier_data):
    """Создаёт курьера, возвращает его данные с id и удаляет после теста."""
    courier = CourierMethods()
    payload = {
        "login": courier_data["login"],
        "password": courier_data["password"],
        "firstName": courier_data["first_name"],
    }
    courier.create_courier(payload)
    courier_id = courier.get_courier_id(courier_data["login"], courier_data["password"])
    data = dict(courier_data, id=courier_id)
    yield data
    courier.delete_courier_by_credentials(data["login"], data["password"])


@pytest.fixture
def created_order():
    """Создаёт заказ, возвращает трек-номер и отменяет заказ после теста."""
    orders = OrderMethods()
    response = orders.create_order(ORDER_PAYLOAD)
    track = response.json()["track"]
    yield track
    orders.cancel_order(track)