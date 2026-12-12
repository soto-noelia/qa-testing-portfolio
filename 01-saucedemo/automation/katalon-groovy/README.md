# Automatización SauceDemo — Katalon Studio (Groovy)

Misma cobertura que la carpeta `selenium-python/` (10 TC de prioridad Alta), pero con Katalon en modo **Script** en lugar de código standalone — para mostrar en el portfolio manejo de una herramienta low-code/enterprise, no solo automatización 100% en código.

## Cómo montar el proyecto en Katalon Studio

1. Instalá [Katalon Studio](https://katalon.com/katalon-studio) (versión Community, gratuita).
2. `File > New > Project` → nombralo `SauceDemo_Katalon`.
3. Recreá los Test Objects listados en [`object-repository.md`](./object-repository.md) (5-10 minutos, ver instrucciones ahí).
4. Por cada archivo en `scripts/`, creá un Test Case nuevo (`Test Cases > New > Test Case`) con el mismo nombre, abrí la pestaña **Script** y pegá el contenido del `.groovy` correspondiente.
5. Agrupá los Test Cases en un Test Suite (`Test Suites > New > Test Suite`) llamado `Smoke Suite` — ver [`test-suite.md`](./test-suite.md).
6. Corré el suite contra el navegador Chrome. Katalon genera automáticamente el reporte (HTML/PDF) en `Reports/` — ese es el archivo que sirve como evidencia para el portfolio.

## Estructura de este directorio
```
katalon-groovy/
├── object-repository.md   # Objetos a crear en Katalon (locators documentados)
├── test-suite.md          # Agrupación sugerida del Smoke Suite
└── scripts/
    ├── Login/
    │   ├── TC-001_Login_Credenciales_Validas.groovy
    │   ├── TC-002_Login_Credenciales_Invalidas.groovy
    │   ├── TC-003_Login_Campos_Vacios.groovy
    │   └── TC-014_Login_Usuario_Bloqueado.groovy
    ├── Inventory/
    │   └── TC-004_Visualizacion_Productos.groovy
    ├── Cart/
    │   ├── TC-006_Agregar_Producto_Carrito.groovy
    │   └── TC-007_Eliminar_Producto_Carrito.groovy
    └── Checkout/
        ├── TC-008_Validacion_Campos_Obligatorios.groovy
        ├── TC-010_Finalizar_Compra.groovy
        └── TC-020_Compra_Multiples_Productos.groovy
```
