from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from pages.base_page import BasePage
import logging

logger = logging.getLogger(__name__)

class CartPage(BasePage):
    """Page Object del carrito (/cart.html)."""

    NOMBRE_PRODUCTO = (By.CLASS_NAME, "inventory_item_name")
    PRODUCTOS_CARRITO = (By.CLASS_NAME, "cart_item")
    BOTON_CHECKOUT = (By.ID, "checkout")

    def obtener_nombres_productos(self):
        items = self.wait.until(EC.presence_of_all_elements_located(self.PRODUCTOS_CARRITO))
        nombres = [item.find_element(*self.NOMBRE_PRODUCTO).text for item in items]
        logger.info("Productos en el carrito: %s", nombres)
        return nombres

    def ir_a_checkout(self):
        self.hacer_click(self.BOTON_CHECKOUT)
        self.esperar_url("/checkout-step-one.html")
