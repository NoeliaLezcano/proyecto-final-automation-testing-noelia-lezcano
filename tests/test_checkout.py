import pytest

from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
from utils.lector_datos import leer_json


@pytest.mark.parametrize("datos", leer_json("checkout.json"),
                         ids=lambda d: d["nombre"])
def test_11_flujo_completo_de_compra(driver, inventory_page, datos):
    """Flujo completo: producto -> carrito -> checkout -> confirmacion (datos desde JSON)."""
    inventory_page.agregar_primer_producto()
    inventory_page.ir_al_carrito()

    CartPage(driver).ir_a_checkout()

    checkout = CheckoutPage(driver)
    checkout.completar_datos(datos["nombre"], datos["apellido"], datos["codigo_postal"])
    checkout.finalizar_compra()

    mensaje = checkout.obtener_mensaje_confirmacion()

    assert mensaje == "Thank you for your order!", \
        f"ERROR: Mensaje de confirmación inesperado: {mensaje}"
