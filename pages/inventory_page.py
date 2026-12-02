from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from pages.base_page import BasePage
import logging

logger = logging.getLogger(__name__)

class InventoryPage(BasePage):
    """Page Object de la pagina de productos (/inventory.html)."""

    TITULO_SECCION = (By.CLASS_NAME, "title")
    PRODUCTOS = (By.CLASS_NAME, "inventory_item")
    NOMBRE_PRODUCTO = (By.CLASS_NAME, "inventory_item_name")
    PRECIO_PRODUCTO = (By.CLASS_NAME, "inventory_item_price")
    BOTON_MENU = (By.ID, "react-burger-menu-btn")
    FILTRO = (By.CLASS_NAME, "product_sort_container")
    CONTADOR_CARRITO = (By.CLASS_NAME, "shopping_cart_badge")
    ICONO_CARRITO = (By.CLASS_NAME, "shopping_cart_link")

    def obtener_productos(self):
        return self.wait.until(EC.presence_of_all_elements_located(self.PRODUCTOS))

    def obtener_titulo_seccion(self):
        return self.obtener_texto(self.TITULO_SECCION)

    def obtener_titulo_ventana(self):
        return self.driver.title

    def obtener_nombre_primer_producto(self):
        nombre = self.obtener_productos()[0].find_element(*self.NOMBRE_PRODUCTO).text
        logger.info("Nombre del primer producto: '%s'", nombre)
        return nombre

    def obtener_precio_primer_producto(self):
        return self.obtener_productos()[0].find_element(*self.PRECIO_PRODUCTO).text

    def agregar_primer_producto(self):
        """Hace click en 'Add to cart' del primer producto."""
        logger.info("Agregando el primer producto al carrito")
        self.obtener_productos()[0].find_element(By.TAG_NAME, "button").click() 

    def obtener_texto_boton_primer_producto(self):
        """Espera a que el boton cambie a 'Remove' y devuelve su texto."""
        boton = self.obtener_productos()[0].find_element(By.TAG_NAME, "button")
        self.wait.until(EC.text_to_be_present_in_element(
            (By.CSS_SELECTOR, ".inventory_item button"), "Remove"
        ))
        return boton.text

    def obtener_contador_carrito(self):
        return self.obtener_texto(self.CONTADOR_CARRITO)

    def menu_esta_visible(self):
        return self.esta_visible(self.BOTON_MENU)

    def filtro_esta_visible(self):
        return self.esta_visible(self.FILTRO)

    def ir_al_carrito(self):
        self.hacer_click(self.ICONO_CARRITO)
        self.esperar_url("/cart.html")
