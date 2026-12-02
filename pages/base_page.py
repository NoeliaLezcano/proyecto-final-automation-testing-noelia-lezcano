import logging

from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

logger = logging.getLogger(__name__)


class BasePage:
    """Clase base: encapsula las interacciones comunes con el navegador."""

    def __init__(self, driver, timeout=10):
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)

    def abrir(self, url):
        logger.info("Abriendo URL: %s", url)
        self.driver.get(url)

    def encontrar(self, localizador):
        """Espera a que el elemento sea visible y lo devuelve."""
        return self.wait.until(EC.visibility_of_element_located(localizador))

    def encontrar_todos(self, localizador):
        return self.driver.find_elements(*localizador)

    def hacer_click(self, localizador):
        logger.info("Click en: %s", localizador)
        self.wait.until(EC.element_to_be_clickable(localizador)).click()

    def escribir(self, localizador, texto, sensible=False):
        """Escribe en un campo. Si es un dato sensible (contraseña) no se registra en el log."""
        logger.info("Escribiendo en %s: %s", localizador, "********" if sensible else texto)
        elemento = self.encontrar(localizador)
        elemento.clear()
        elemento.send_keys(texto)

    def obtener_texto(self, localizador):
        texto = self.encontrar(localizador).text
        logger.info("Texto obtenido de %s: '%s'", localizador, texto)
        return texto

    def esta_visible(self, localizador):
        return self.encontrar(localizador).is_displayed()

    def esperar_url(self, fragmento):
        logger.info("Esperando que la URL contenga: %s", fragmento)
        self.wait.until(EC.url_contains(fragmento))
