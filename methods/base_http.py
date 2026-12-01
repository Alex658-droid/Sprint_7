
import requests


def request_with_retry(method, url, retries=3, timeout=15, **kwargs):
    """Выполняет запрос с повторными попытками при сетевых сбоях и кодах 5xx.

    Сетевые ошибки (таймаут, обрыв соединения) не маскируются: если все
    попытки исчерпаны, последнее исключение пробрасывается вызывающему коду.
    Паузы между попытками нет, чтобы не скрывать реальное состояние стенда.
    """
    response = None
    last_exception = None
    for _ in range(retries):
        try:
            response = requests.request(method, url, timeout=timeout, **kwargs)
        except requests.exceptions.RequestException as exc:
            last_exception = exc
            continue
        if response.status_code < 500:
            return response
    if last_exception is not None:
        raise last_exception
    return response