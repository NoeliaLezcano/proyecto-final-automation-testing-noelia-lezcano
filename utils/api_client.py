import requests


class ClienteAPI:
    """Cliente HTTP reutilizable: centraliza la URL base y el timeout de las pruebas de API."""

    def __init__(self, url_base="https://jsonplaceholder.typicode.com", timeout=10):
        self.url_base = url_base
        self.timeout = timeout
        self.sesion = requests.Session()

    def get(self, endpoint, **kwargs):
        return self.sesion.get(f"{self.url_base}{endpoint}", timeout=self.timeout, **kwargs)

    def post(self, endpoint, datos):
        return self.sesion.post(f"{self.url_base}{endpoint}", json=datos, timeout=self.timeout)

    def delete(self, endpoint):
        return self.sesion.delete(f"{self.url_base}{endpoint}", timeout=self.timeout)