import logging

import requests

logger = logging.getLogger(__name__)


class ClienteAPI:
    """Cliente HTTP reutilizable: centraliza la URL base y el timeout de las pruebas de API."""

    def __init__(self, url_base="https://jsonplaceholder.typicode.com", timeout=10):
        self.url_base = url_base
        self.timeout = timeout
        self.sesion = requests.Session()

    def get(self, endpoint, **kwargs):
        logger.info("GET %s%s", self.url_base, endpoint)
        respuesta = self.sesion.get(f"{self.url_base}{endpoint}", timeout=self.timeout, **kwargs)
        self._registrar_respuesta(respuesta)
        return respuesta
    
    def post(self, endpoint, datos):
        logger.info("POST %s%s | datos enviados: %s", self.url_base, endpoint, datos)
        respuesta = self.sesion.post(f"{self.url_base}{endpoint}", json=datos, timeout=self.timeout)
        self._registrar_respuesta(respuesta)
        return respuesta
    
    def delete(self, endpoint):
        logger.info("DELETE %s%s", self.url_base, endpoint)
        respuesta = self.sesion.delete(f"{self.url_base}{endpoint}", timeout=self.timeout)
        self._registrar_respuesta(respuesta)
        return respuesta

    @staticmethod
    def _registrar_respuesta(respuesta):
        logger.info("Respuesta: status %s en %.0f ms", respuesta.status_code,
                    respuesta.elapsed.total_seconds() * 1000)
