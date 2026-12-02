import base64
import logging
import re
from datetime import datetime
from pathlib import Path

import pytest
from pytest_html import extras
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager

from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage

CARPETA_CAPTURAS = Path(__file__).resolve().parent / "screenshots"

logger = logging.getLogger(__name__)


def pytest_html_report_title(report):
    """Titulo del reporte HTML."""
    report.title = "Reporte de Pruebas - Proyecto Final Automation Testing"


@pytest.fixture(autouse=True)
def registrar_inicio_y_fin(request):
    """Marca en el log donde empieza y termina cada test (facilita la depuracion)."""
    logger.info("===== INICIO DEL TEST: %s =====", request.node.name)
    yield
    logger.info("===== FIN DEL TEST: %s =====", request.node.name)


@pytest.fixture
def driver():
    """Abre Chrome para cada test (tests independientes) y lo cierra al final."""
    logger.info("Abriendo navegador Chrome")
    service = Service(ChromeDriverManager().install())
    options = Options()
    options.add_argument('--lang=es')

    # Evita el aviso de Chrome sobre contraseñas filtradas, que puede interferir con los clicks durante los tests.
    options.add_experimental_option("prefs", {
        "credentials_enable_service": False,
        "profile.password_manager_enabled": False,
        "profile.password_manager_leak_detection": False,
    })
    options.add_argument("--disable-save-password-bubble")
    options.add_experimental_option("excludeSwitches", ["enable-automation"])

    driver = webdriver.Chrome(service=service, options=options)
    driver.maximize_window()

    yield driver

    logger.info("Cerrando navegador Chrome")
    driver.quit()


@pytest.fixture
def inventory_page(driver):
    """Deja al test ya logueado con standard_user, en la pagina de productos."""
    login = LoginPage(driver).cargar()
    login.hacer_login("standard_user", "secret_sauce")
    pagina = InventoryPage(driver)
    pagina.esperar_url("/inventory.html")
    return pagina


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """
    Si un test de UI falla:
    1) guarda un screenshot en /screenshots: AAAAMMDD_HHMMSS_nombre_del_test.png
    2) lo incrusta en el reporte HTML
    """
    resultado = yield
    reporte = resultado.get_result()

    if reporte.when not in ("setup", "call") or not reporte.failed:
        return

    driver = item.funcargs.get("driver")
    if driver is None:  # tests de API: no hay navegador
        return

    try:
        captura_png = driver.get_screenshot_as_png()
    except Exception as error:
        logger.error("No se pudo tomar el screenshot de '%s': %s", item.name, error)
        return

    CARPETA_CAPTURAS.mkdir(exist_ok=True)
    marca_tiempo = datetime.now().strftime("%Y%m%d_%H%M%S")
    nombre_test = re.sub(r"[^\w\-]", "_", item.name)
    ruta = CARPETA_CAPTURAS / f"{marca_tiempo}_{nombre_test}.png"
    ruta.write_bytes(captura_png)
    logger.error("El test '%s' FALLÓ. Screenshot guardado en: %s", item.name, ruta)

    captura_base64 = base64.b64encode(captura_png).decode("utf-8")
    reporte.extras = getattr(reporte, "extras", []) + [extras.png(captura_base64, name="Screenshot")]
    