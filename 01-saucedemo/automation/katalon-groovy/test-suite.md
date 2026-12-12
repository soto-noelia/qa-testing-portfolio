# Test Suite sugerido — Smoke Suite (Katalon)

Agrupá estos 10 Test Cases, en este orden, dentro de un Test Suite llamado `Smoke Suite`:

1. TC-001 — Login credenciales válidas
2. TC-002 — Login credenciales inválidas
3. TC-003 — Login campos vacíos
4. TC-014 — Login usuario bloqueado
5. TC-004 — Visualización de productos
6. TC-006 — Agregar producto al carrito
7. TC-007 — Eliminar producto del carrito
8. TC-008 — Checkout: validación de campos obligatorios
9. TC-010 — Finalizar compra exitosamente
10. TC-020 — Finalizar compra con múltiples productos

## Configuración recomendada del Test Suite
- **Run Mode:** Sequential (los casos son independientes entre sí, no requiere paralelismo)
- **Browser:** Chrome
- **Retry:** 0 (no reintentar fallos automáticamente; en un portfolio interesa ver el resultado real, no enmascarar flakiness)
- **Report format:** HTML — es el que después subís como evidencia

## Al finalizar la ejecución
Katalon deja el reporte en `Reports/<fecha>_<hora>/Report.html` dentro del proyecto. Copiá ese archivo (o una captura del resumen) a la carpeta `evidencias/` del proyecto para dejarlo documentado en el portfolio.
