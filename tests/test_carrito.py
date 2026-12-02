from pages.cart_page import CartPage


def test_06_añadir_producto_al_carrito(inventory_page):
    inventory_page.agregar_primer_producto()

    texto_boton = inventory_page.obtener_texto_boton_primer_producto()

    assert texto_boton == "Remove", 'ERROR: el boton no cambio a "Remove"'


def test_07_verificar_contador_carrito(inventory_page):
    inventory_page.agregar_primer_producto()

    contador = inventory_page.obtener_contador_carrito()

    assert contador == "1", f"ERROR: Se esperaba 1, obtuvo {contador}"


def test_08_navegar_carrito(driver, inventory_page):
    inventory_page.ir_al_carrito()

    assert "/cart.html" in driver.current_url, "ERROR: No se redirigió a /cart.html"


def test_09_comprobar_producto_en_el_carrito(driver, inventory_page):
    nombre_agregado = inventory_page.obtener_nombre_primer_producto()
    inventory_page.agregar_primer_producto()
    inventory_page.ir_al_carrito()

    nombres_en_carrito = CartPage(driver).obtener_nombres_productos()

    assert nombres_en_carrito == [nombre_agregado], \
        f"ERROR: Se esperaba [{nombre_agregado}], obtuvo {nombres_en_carrito}"
