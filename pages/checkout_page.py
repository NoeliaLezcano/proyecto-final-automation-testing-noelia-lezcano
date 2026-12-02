from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class CheckoutPage(BasePage):
    """Page Object del proceso de compra (pasos 1, 2 y confirmacion)."""

    CAMPO_NOMBRE = (By.ID, "first-name")
    CAMPO_APELLIDO = (By.ID, "last-name")
    CAMPO_CODIGO_POSTAL = (By.ID, "postal-code")
    BOTON_CONTINUAR = (By.ID, "continue")
    BOTON_FINALIZAR = (By.ID, "finish")
    MENSAJE_CONFIRMACION = (By.CLASS_NAME, "complete-header")

    def completar_datos(self, nombre, apellido, codigo_postal):
        self.escribir(self.CAMPO_NOMBRE, nombre)
        self.escribir(self.CAMPO_APELLIDO, apellido)
        self.escribir(self.CAMPO_CODIGO_POSTAL, codigo_postal)
        self.hacer_click(self.BOTON_CONTINUAR)
        self.esperar_url("/checkout-step-two.html")

    def finalizar_compra(self):
        self.hacer_click(self.BOTON_FINALIZAR)
        self.esperar_url("/checkout-complete.html")

    def obtener_mensaje_confirmacion(self):
        return self.obtener_texto(self.MENSAJE_CONFIRMACION)
