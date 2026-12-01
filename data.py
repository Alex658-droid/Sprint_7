BASE_URL = "https://qa-scooter.praktikum-services.ru"

# Базовое тело запроса на создание заказа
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

# Варианты цветов для параметризации: словари подставляются в payload напрямую,
# поэтому тесту не нужны условия. Пустой словарь = заказ без поля color.
COLOR_OPTIONS = [
    {"color": ["BLACK"]},
    {"color": ["GREY"]},
    {"color": ["BLACK", "GREY"]},
    {},
]


# Ожидаемые сообщения об ошибках стенда (сверены с фактическими ответами 30.11.2026)
ERROR_LOGIN_ALREADY_USED = "Этот логин уже используется. Попробуйте другой."
ERROR_COURIER_NOT_ENOUGH_DATA = "Недостаточно данных для создания учетной записи"
ERROR_LOGIN_NOT_ENOUGH_DATA = "Недостаточно данных для входа"
ERROR_ACCOUNT_NOT_FOUND = "Учетная запись не найдена"
ERROR_COURIER_NOT_FOUND = "Курьера с таким id нет."          # с точкой на конце
ERROR_DELETE_WITHOUT_ID = "Not Found."                        # DELETE без id отвечает этим
ERROR_COURIER_ID_NOT_FOUND = "Курьера с таким id не существует"   # accept: нет такого курьера
ERROR_ORDER_NOT_FOUND = "Заказа с таким id не существует"     # accept: нет такого заказа
ERROR_NOT_ENOUGH_DATA_FOR_SEARCH = "Недостаточно данных для поиска"  # 400 у accept и track
ERROR_ORDER_TRACK_NOT_FOUND = "Заказ не найден"