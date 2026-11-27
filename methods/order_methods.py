import allure

from data import BASE_URL
from methods.base_http import request_with_retry


class OrderMethods:

    @allure.step("Создать заказ")
    def create_order(self, payload):
        return request_with_retry("POST", f"{BASE_URL}/api/v1/orders", json=payload)

    @allure.step("Получить список заказов")
    def get_orders_list(self):
        return request_with_retry("GET", f"{BASE_URL}/api/v1/orders", retries=3, pause=3, timeout=30)

    @allure.step("Принять заказ {order_id} курьером {courier_id}")
    def accept_order(self, order_id, courier_id=None):
        params = {"courierId": courier_id} if courier_id is not None else {}
        return request_with_retry("PUT", f"{BASE_URL}/api/v1/orders/accept/{order_id}", params=params)

    @allure.step("Получить заказ по номеру: {track}")
    def get_order_by_number(self, track=None):
        params = {"t": track} if track is not None else {}
        return request_with_retry("GET", f"{BASE_URL}/api/v1/orders/track", params=params)

    @allure.step("Отменить заказ с трек-номером: {track}")
    def cancel_order(self, track):
        return request_with_retry("PUT", f"{BASE_URL}/api/v1/orders/cancel", params={"track": track})