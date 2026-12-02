def test_02_verificar_inventario(inventory_page):
    titulo_ventana = inventory_page.obtener_titulo_ventana()
    titulo_seccion = inventory_page.obtener_titulo_seccion()

    assert titulo_ventana == "Swag Labs", f'ERROR: Titulo de ventana esperado "Swag Labs", Obtenido {titulo_ventana}'
    assert titulo_seccion == "Products", f'ERROR: Titulo de seccion esperado "Products", Obtenido {titulo_seccion}'


def test_03_productos_visibles(inventory_page):
    productos = inventory_page.obtener_productos()

    assert len(productos) > 0, "ERROR: No se encontraron productos visibles"


def test_04_nombre_y_precio_primer_producto(inventory_page):
    nombre = inventory_page.obtener_nombre_primer_producto()
    precio = inventory_page.obtener_precio_primer_producto()

    assert nombre != "", "ERROR: El nombre está vacío"
    assert precio.startswith("$"), "ERROR: El precio no tiene el formato esperado"

    print(f"Primer producto: {nombre} - {precio}")


def test_05_validar_interfaz(inventory_page):
    assert inventory_page.menu_esta_visible(), "ERROR: Menu no esta visible"
    assert inventory_page.filtro_esta_visible(), "ERROR: Filtro no esta visible"
