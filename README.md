# Proyecto Final - Automatización de Testing

## Propósito del proyecto

Framework de automatización de pruebas que cubre dos capas:

- **Pruebas de UI** sobre el sitio de práctica [SauceDemo](https://www.saucedemo.com/): login (exitoso y negativo), inventario de productos, carrito y flujo completo de compra (checkout).
- **Pruebas de API** sobre [JSONPlaceholder](https://jsonplaceholder.typicode.com/): métodos GET, POST y DELETE, escenarios de éxito y error, y encadenamiento de peticiones.

Incluye datos de prueba externos (CSV y JSON), capturas de pantalla automáticas ante fallos, logging detallado y reportes HTML.

## Tecnologías utilizadas

- **Python:** lenguaje de programación principal.
- **Pytest:** ejecución y organización de las pruebas.
- **Selenium WebDriver:** automatización de la interfaz web.
- **WebDriver Manager:** gestión automática de ChromeDriver.
- **Requests:** pruebas de API.
- **pytest-html:** generación de reportes HTML.
- **Git y GitHub:** control de versiones y repositorio.

## Estructura del proyecto

```
├── pages/                 # Page Objects (patrón Page Object Model)
│   ├── base_page.py       # Acciones comunes (click, escribir, esperas, logging)
│   ├── login_page.py
│   ├── inventory_page.py
│   ├── cart_page.py
│   └── checkout_page.py
├── tests/
│   ├── test_login.py      # Login exitoso y escenarios negativos
│   ├── test_inventario.py # Verificación de la página de productos
│   ├── test_carrito.py    # Agregar producto y verificar carrito
│   ├── test_checkout.py   # Flujo completo de compra
│   └── test_api.py        # Pruebas de API (GET, POST, DELETE)
├── data/
│   ├── login_negativo.csv # Datos para los logins inválidos
│   └── checkout.json      # Datos para el checkout
├── utils/
│   ├── lector_datos.py    # Lectura de archivos CSV y JSON
│   └── api_client.py      # Cliente HTTP reutilizable con logging
├── screenshots/           # Capturas automáticas de tests fallidos
├── reports/               # Reporte HTML y archivo de log
├── conftest.py            # Fixtures, hook de screenshots y título del reporte
├── pytest.ini             # Configuración de pytest, reporte HTML y logging
└── requirements.txt
```

## Instalación de dependencias

Requisitos previos: Python 3 y Google Chrome instalados.

1. Clonar el repositorio y acceder a la carpeta del proyecto.

2. Crear un entorno virtual:

   ```
   python -m venv venv
   ```

3. Activar el entorno virtual en Windows PowerShell:

   ```
   .\venv\Scripts\Activate.ps1
   ```

4. Instalar las dependencias:

   ```
   python -m pip install -r requirements.txt
   ```

## Ejecución de las pruebas

Ejecutar todas las pruebas (UI y API):

```
pytest -v
```

Ejecutar solo un grupo de pruebas:

```
pytest tests/test_api.py -v        # solo API
pytest tests/test_login.py -v      # solo login
pytest -k "checkout" -v            # tests cuyo nombre contenga "checkout"
```

Cada prueba de UI abre su propio navegador, por lo que son independientes entre sí: la falla de una no afecta a las demás.

## Interpretación de los reportes generados

Al finalizar cada ejecución se generan tres tipos de evidencia:

### 1. Reporte HTML: `reports/reporte.html`

Se abre con doble click en cualquier navegador. Contiene:

- **Resumen superior:** cantidad de tests pasados, fallados y duración total.
- **Tabla de resultados:** cada test con su estado (`Passed` / `Failed`) y su duración.
- **Detalle de un test:** al hacer click en su fila se expande el log de esa prueba y, si falló, el mensaje de error y la **captura de pantalla** del momento del fallo.
- **Filtros:** casillas para mostrar u ocultar tests según su estado.

### 2. Log de ejecución: `reports/ejecucion.log`

Registra los pasos clave de cada prueba, con el formato `fecha hora | nivel | módulo | mensaje`:

- Inicio y fin de cada test.
- Acciones de UI (URL abierta, clicks, texto ingresado; las contraseñas se enmascaran).
- Peticiones de API con su método, URL, código de estado y tiempo de respuesta.
- Líneas de nivel `ERROR` cuando un test falla, con la ruta de su screenshot.

El archivo se sobrescribe en cada ejecución y refleja siempre la última corrida.

### 3. Capturas de pantalla: `screenshots/`

Cuando falla una prueba de UI se guarda una imagen con el formato `AAAAMMDD_HHMMSS_nombre_del_test.png` (por ejemplo `20261202_033400_test_02_verificar_inventario.png`), lo que permite identificar cuándo y en qué test ocurrió el fallo.

## Agregar nuevas pruebas

1. Si es una pantalla nueva, crear su clase en `pages/` heredando de `BasePage`.
2. Crear el test en `tests/` usando las fixtures de `conftest.py` (`driver`, `inventory_page`).
3. Si necesita varios conjuntos de datos, agregar un archivo en `data/` y leerlo con `utils/lector_datos.py` más `@pytest.mark.parametrize`.
