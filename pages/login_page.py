import logging

from selenium.webdriver.common.by import By
from pages.base_page import BasePage

logger = logging.getLogger(__name__)


class LoginPage(BasePage):
    """Page Object de la pantalla de login de SauceDemo."""

    URL = "https://www.saucedemo.com/"

    CAMPO_USUARIO = (By.ID, "user-name")
    CAMPO_PASSWORD = (By.ID, "password")
    BOTON_LOGIN = (By.ID, "login-button")
    MENSAJE_ERROR = (By.CSS_SELECTOR, "[data-test='error']")

    def cargar(self):
        self.abrir(self.URL)
        return self

    def hacer_login(self, usuario, contraseña):
        logger.info("Intentando login con el usuario: '%s'", usuario)
        self.escribir(self.CAMPO_USUARIO, usuario)
        self.escribir(self.CAMPO_PASSWORD, contraseña, sensible=True)
        self.hacer_click(self.BOTON_LOGIN)

    def obtener_mensaje_error(self):
        return self.obtener_texto(self.MENSAJE_ERROR)
