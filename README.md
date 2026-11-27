
# Тестирование API сервиса «Яндекс Самокат»

Автоматизированные тесты REST API учебного стенда qa-scooter.praktikum-services.ru
(курс «Автоматизация тестирования на Python», Яндекс Практикум).

## Стек

- Python 3.14, pytest, requests
- allure-pytest — отчётность
- Паттерн Page Object для API: методы работы с ручками вынесены в `methods/`

## Структура

- `data.py` — базовый URL и генерация тестовых данных
- `methods/base_http.py` — HTTP-запросы с ретраями при 5xx и сетевых ошибках
- `methods/courier_methods.py` — ручки курьеров (создание, логин, удаление)
- `methods/order_methods.py` — ручки заказов (создание, приём, отмена, поиск по треку)
- `conftest.py` — фикстуры: генерация данных курьера, создание и удаление курьеров
- `tests/` — 25 тестов по 7 группам ручек

## Запуск

```bash
pip install -r requirements.txt
pytest tests/ -v --alluredir=allure-results
allure generate allure-results -o allure-report --clean