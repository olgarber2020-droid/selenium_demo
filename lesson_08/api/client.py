"""Тонкая обёртка над requests для работы с API Yougile."""

import requests

DEFAULT_BASE_URL = "https://ru.yougile.com/api-v2"


class YougileClient:
    """HTTP-клиент: базовый URL, токен и общая сессия."""

    def __init__(self, token, base_url=DEFAULT_BASE_URL, timeout=15):
        self.base_url = base_url.rstrip("/")
        self.timeout = timeout
        self.session = requests.Session()
        self.session.headers.update(
            {
                "Authorization": "Bearer {}".format(token),
                "Content-Type": "application/json",
                "Accept": "application/json",
            }
        )

    def request(self, method, path, **kwargs):
        url = "{}{}".format(self.base_url, path)
        kwargs.setdefault("timeout", self.timeout)
        return self.session.request(method, url, **kwargs)

    def get(self, path, **kwargs):
        return self.request("GET", path, **kwargs)

    def post(self, path, **kwargs):
        return self.request("POST", path, **kwargs)

    def put(self, path, **kwargs):
        return self.request("PUT", path, **kwargs)

    def close(self):
        self.session.close()
