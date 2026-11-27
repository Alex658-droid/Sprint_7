
import time

import requests


def request_with_retry(method, url, retries=3, pause=2, timeout=15, **kwargs):
    """Выполняет запрос с повторными попытками при сетевых ошибках и кодах 5xx."""
    last_exception = None
    for attempt in range(retries):
        try:
            response = requests.request(method, url, timeout=timeout, **kwargs)
        except requests.exceptions.RequestException as exc:
            last_exception = exc
            time.sleep(pause)
            continue
        if response.status_code < 500:
            return response
        time.sleep(pause)
    if last_exception is not None:
        raise last_exception
    return response