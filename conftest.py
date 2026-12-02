import re
from datetime import datetime
from pathlib import Path

import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager

from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage

CARPETA_CAPTURAS = Path(__file__).resolve().parent / "screenshots"


@pytest.fixture
def driver():
    """Abre Chrome para cada test (tests independientes) y lo cierra al final."""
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
    """Si un test de UI falla, guarda un screenshot: AAAAMMDD_HHMMSS_nombre_del_test.png"""
    resultado = yield
    reporte = resultado.get_result()

    if reporte.when == "call" and reporte.failed:
        driver = item.funcargs.get("driver")
        if driver is not None:
            CARPETA_CAPTURAS.mkdir(exist_ok=True)
            marca_tiempo = datetime.now().strftime("%Y%m%d_%H%M%S")
            nombre_test = re.sub(r"[^\w\-]", "_", item.name)
            ruta = CARPETA_CAPTURAS / f"{marca_tiempo}_{nombre_test}.png"
            driver.save_screenshot(str(ruta))
            print(f"\nScreenshot guardado en: {ruta}")
