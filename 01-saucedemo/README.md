# `01` SauceDemo — Testing manual + automatización

[![Sitio](https://img.shields.io/badge/sitio-saucedemo.com-0B6B73?style=flat-square)](https://www.saucedemo.com)
[![Estado](https://img.shields.io/badge/estado-terminado-13212B?style=flat-square)](#)

**Pruebas sobre el flujo crítico de un e-commerce (login, catálogo, carrito y checkout), con reporte de defectos y automatización de los casos de prioridad alta.**

---

## `01` Objetivo
Validar las funcionalidades principales de SauceDemo y detectar defectos, siguiendo un flujo de trabajo de QA completo: planificación, escenarios, casos de prueba, smoke testing, reporte de bugs y reporte final de calidad.

SauceDemo incluye usuarios de prueba con fallas a propósito (`problem_user`, `locked_out_user`, `performance_glitch_user`), lo que permite encontrar bugs reales.

## `02` Alcance y entorno
- **Incluido:** login y logout, productos (visualización y ordenamiento), carrito, checkout y menú lateral.
- **Tipos de testing:** funcional, UI, smoke y exploratorio.
- **Entorno:** Google Chrome · Windows 11.

![Mapa mental de SauceDemo](manual/mapa-mental-saucedemo.png)

## `03` Resultados

| Métrica | Valor |
|---|---|
| Casos de prueba ejecutados | 20 |
| Aprobados | 16 |
| Fallidos | 4 |
| Smoke tests | 5 de 5 aprobados |
| Bugs reportados | 4 |

## `04` Bugs encontrados

| ID | Caso | Defecto | Severidad | Evidencia |
|---|---|---|---|---|
| BR-001 | TC-011 | Reset App State reinicia el carrito pero no el estado completo de la aplicación | Media | [BUG-001](screenshots/BUG-001.png) |
| BR-002 | TC-015 | Con `problem_user`, los productos muestran imágenes aleatorias y redirigen a otro producto | Alta | [BUG-002](screenshots/BUG-002.png) |
| BR-003 | TC-017 | Las imágenes de los productos no se visualizan correctamente | Alta | [BUG-002](screenshots/BUG-002.png) |
| BR-004 | TC-019 | Reset App State no limpia por completo el estado del carrito | Media | [BUG-003](screenshots/BUG-003.png) |

**Conclusión:** el flujo principal funciona de forma estable, pero hay defectos funcionales y visuales que conviene corregir antes de considerar la versión estable.

## `05` Automatización
Los 10 casos de prioridad alta, automatizados con **[Selenium + Python](automation/selenium-python)**, pytest y Page Object Model: login (válido, inválido, campos vacíos y usuario bloqueado), productos, carrito y checkout.

**Resultado:** 10 de 10 tests aprobados (ejecución local en Chrome, 43 segundos).

![Ejecución de los tests automatizados](automation/selenium-python/evidencia/ejecucion-tests.png)

## `06` Próximos pasos
- Automatizar los 20 casos, incluidos los que hoy fallan con `problem_user` y Reset App State, para que los bugs queden detectados automáticamente.
- Llevar la suite a Katalon Studio y comparar los dos enfoques: código y low-code.

## `07` Estructura
```text
01-saucedemo/
├── manual/
│   ├── proyecto-testing-saucedemo.docx   alcance, entorno y tipos de testing
│   ├── testing-saucedemo.xlsx            escenarios, casos, smoke, bugs y dashboard
│   ├── quality-report-saucedemo.docx     resumen de resultados
│   └── mapa-mental-saucedemo.png         módulos de la aplicación
├── screenshots/                          evidencias de los bugs
└── automation/
    └── selenium-python/                  framework de tests + evidencia de ejecución
```

---

<sub>[← Volver al portfolio de QA](../README.md)</sub>
