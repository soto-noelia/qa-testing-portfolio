# `02` Automation Exercise — Testing manual

[![Sitio](https://img.shields.io/badge/sitio-automationexercise.com-0B6B73?style=flat-square)](https://www.automationexercise.com)
[![Estado](https://img.shields.io/badge/estado-en_progreso-13212B?style=flat-square)](#)

**Segundo proyecto de QA: suma un test plan formal y trazabilidad completa entre requerimientos, escenarios y casos de prueba.**

---

## `01` Objetivo
Validar los módulos críticos de un e-commerce más completo que SauceDemo (registro, login, catálogo, carrito, checkout y suscripción), y dejar una base sólida para automatizar los casos de mayor prioridad.

## `02` Alcance y entorno
- **Incluido:** registro, login y logout · productos (listado, detalle, búsqueda, categoría, marca y reseñas) · carrito · checkout · suscripción al newsletter.
- **Excluido:** el módulo de API Testing del sitio.
- **Tipos de testing:** funcional, UI, smoke y exploratorio.
- **Entorno:** Google Chrome · Windows 11.

## `03` Qué hay hasta ahora

| Entregable | Estado |
|---|---|
| Test plan (estrategia, criterios de entrada y salida, riesgos) | Listo |
| Test scenarios | Listo |
| Matriz de trazabilidad (RTM): requerimiento → escenario → caso | Listo |
| 20 casos de prueba, positivos y negativos, con prioridad | Listo |
| Smoke suite con los 5 flujos críticos | Listo |
| Dashboard de métricas | Listo, se completa con la ejecución |
| Ejecución, reporte de bugs y quality report | Pendiente |

## `04` Hallazgos a confirmar en la ejecución
- El carrusel *Recommended Items* muestra el precio en lugar del nombre de un producto (TC-015).
- El pie de página muestra un año de copyright desactualizado en todo el sitio (TC-020).

## `05` Estructura
```text
02-automationexercise/
└── manual/
    ├── test-plan-automationexercise.docx         plan de pruebas
    ├── proyecto-testing-automationexercise.docx  alcance, entorno y tipos de testing
    └── testing-automationexercise.xlsx           escenarios, RTM, casos, smoke, bugs y dashboard
```

---

<sub>[← Volver al portfolio de QA](../README.md)</sub>
