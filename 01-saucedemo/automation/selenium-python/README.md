# Automatización SauceDemo — Selenium + Python (Page Object Model)

## Cobertura
10 test cases de prioridad **Alta** de `testing-saucedemo.xlsx` (hoja `Test Cases`):

| Test | TC ID | Módulo |
|---|---|---|
| `test_TC001_login_credenciales_validas` | TC-001 | Login |
| `test_TC002_login_credenciales_invalidas` | TC-002 | Login |
| `test_TC003_login_campos_vacios` | TC-003 | Login |
| `test_TC014_login_usuario_bloqueado` | TC-014 | Login |
| `test_TC004_visualizacion_productos` | TC-004 | Inventory |
| `test_TC006_agregar_producto_carrito` | TC-006 | Cart |
| `test_TC007_eliminar_producto_carrito` | TC-007 | Cart |
| `test_TC008_checkout_campos_obligatorios` | TC-008 | Checkout |
| `test_TC010_finalizar_compra_exitosa` | TC-010 | Checkout |
| `test_TC020_finalizar_compra_multiples_productos` | TC-020 | Checkout |

## Estructura (Page Object Model)
```
selenium-python/
├── pages/              # Un archivo por página, encapsula locators + acciones
│   ├── base_page.py    # Métodos comunes (click, type, waits explícitos)
│   ├── login_page.py
│   ├── inventory_page.py
│   ├── cart_page.py
│   └── checkout_page.py
├── tests/              # Un archivo por módulo funcional, referencian el TC-ID
│   ├── test_login.py
│   ├── test_inventory.py
│   ├── test_cart.py
│   └── test_checkout.py
├── conftest.py         # Fixture del driver + credenciales de usuarios de prueba
├── pytest.ini
└── requirements.txt
```

## Cómo correrlo
```bash
cd selenium-python
pip install -r requirements.txt
pytest                      # corre en modo headless por defecto
HEADLESS=false pytest       # para ver el navegador en pantalla (en PowerShell: $env:HEADLESS="false"; pytest)
```
Esto genera `report.html` con el resultado de la ejecución.

**Requisito:** Google Chrome instalado. Selenium 4 gestiona el driver automáticamente (Selenium Manager), no hace falta descargar `chromedriver` a mano.
