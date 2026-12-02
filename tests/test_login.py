import pytest

from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from utils.lector_datos import leer_csv


def test_01_login(driver):
    login = LoginPage(driver).cargar()
    login.hacer_login("standard_user", "secret_sauce")

    InventoryPage(driver).esperar_url("/inventory.html")

    assert "/inventory.html" in driver.current_url, "ERROR: No se redirigió a /inventory.html"


@pytest.mark.parametrize("datos", leer_csv("login_negativo.csv"),
                         ids=lambda d: d["usuario"] or "usuario_vacio")
def test_10_login_negativo(driver, datos):
    """Escenario negativo: credenciales invalidas leidas desde CSV."""
    login = LoginPage(driver).cargar()
    login.hacer_login(datos["usuario"], datos["password"])

    mensaje = login.obtener_mensaje_error()

    assert "/inventory.html" not in driver.current_url, "ERROR: Se permitió el acceso con datos inválidos"
    assert mensaje == datos["mensaje_esperado"], \
        f'ERROR: Mensaje esperado "{datos["mensaje_esperado"]}", Obtenido "{mensaje}"'
