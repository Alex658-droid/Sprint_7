BASE_URL = "https://qa-scooter.praktikum-services.ru"

# Базовое тело запроса на создание заказа (цвет задаётся в тестах)
ORDER_PAYLOAD = {
    "firstName": "Иван",
    "lastName": "Петров",
    "address": "ул. Садовая-Кудринская, 12",
    "metroStation": 4,
    "phone": "+79164445577",
    "rentTime": 3,
    "deliveryDate": "2026-12-01",
    "comment": "Оставьте у входа в арку",
}

# Варианты цветов для параметризации: один, другой, оба и без цвета
COLOR_OPTIONS = [
    ["BLACK"],
    ["GREY"],
    ["BLACK", "GREY"],
    None,
]