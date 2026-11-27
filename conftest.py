import allure
import pytest

from data import ORDER_PAYLOAD
from generate_courier import generate_courier_data
from methods.courier_methods import CourierMethods
from methods.order_methods import OrderMethods


@pytest.fixture
def courier_data():
    """Генерирует уникальные данные курьера, удаляет его после теста, если он создался."""
    courier = CourierMethods()
    payload = generate_courier_data()
    data = {
        "login": payload["login"],
        "password": payload["password"],
        "first_name": payload["firstName"],
    }
    yield data
    courier_id = courier.get_courier_id(data["login"], data["password"])
    if courier_id is not None:
        courier.delete_courier(courier_id)



@pytest.fixture
def registered_courier(courier_data):
    """Создаёт курьера, возвращает его данные и id, удаляет после теста."""
    courier = CourierMethods()
    payload = {
        "login": courier_data["login"],
        "password": courier_data["password"],
        "firstName": courier_data["first_name"],
    }
    response = courier.create_courier(payload)
    assert response.status_code in (201, 409), (
        f"Не удалось создать курьера: {response.status_code}, {response.text}"
    )
    courier_id = courier.get_courier_id(payload["login"], payload["password"])
    assert courier_id is not None, "Курьер создан, но id не получен"
    data = dict(courier_data, id=courier_id)

    yield data

    courier.delete_courier(courier_id)


@pytest.fixture
def created_order():
    """Создаёт заказ, возвращает трек-номер и отменяет заказ после теста."""
    orders = OrderMethods()
    response = orders.create_order(ORDER_PAYLOAD)
    assert response.status_code == 201
    track = response.json()["track"]
    yield track
    orders.cancel_order(track)