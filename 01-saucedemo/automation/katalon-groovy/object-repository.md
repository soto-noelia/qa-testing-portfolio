# Object Repository — SauceDemo (Katalon)

Katalon guarda cada objeto como un `.rs` dentro de `Object Repository/`, creado normalmente con el **Spy Web** o el grabador. Acá están documentados los objetos que usan los scripts de `scripts/` (mismo nombre y locator), para recrearlos con "New > Test Object" o grabando con el Spy.

Convención de carpetas sugerida dentro de Object Repository: `Page_SauceDemo/<Modulo>/<nombre_objeto>`

| Objeto | Página | Tipo de locator | Valor |
|---|---|---|---|
| `input_username` | Login | id | `user-name` |
| `input_password` | Login | id | `password` |
| `button_login` | Login | id | `login-button` |
| `label_error` | Login | css | `[data-test='error']` |
| `list_inventory_item` | Inventory | class | `inventory_item` |
| `label_item_name` | Inventory | class | `inventory_item_name` |
| `label_cart_badge` | Inventory | class | `shopping_cart_badge` |
| `link_cart` | Inventory | class | `shopping_cart_link` |
| `button_menu` | Inventory | id | `react-burger-menu-btn` |
| `link_reset_app_state` | Inventory | id | `reset_sidebar_link` |
| `link_logout` | Inventory | id | `logout_sidebar_link` |
| `button_add_to_cart_backpack` | Cart | id | `add-to-cart-sauce-labs-backpack` |
| `button_add_to_cart_bike_light` | Cart | id | `add-to-cart-sauce-labs-bike-light` |
| `list_cart_item` | Cart | class | `cart_item` |
| `button_remove` | Cart | css | `button.cart_button` |
| `button_checkout` | Cart | id | `checkout` |
| `input_first_name` | Checkout | id | `first-name` |
| `input_last_name` | Checkout | id | `last-name` |
| `input_postal_code` | Checkout | id | `postal-code` |
| `button_continue` | Checkout | id | `continue` |
| `button_finish` | Checkout | id | `finish` |
| `label_summary_total` | Checkout | class | `summary_total_label` |
| `label_complete_header` | Checkout | class | `complete-header` |

## Cómo recrearlos rápido
1. En Katalon Studio: click derecho en `Object Repository` → `New` → `Test Object`.
2. Nombre = columna "Objeto" de la tabla. Selection Method = **XPath** o **CSS** (para los `id`, usá `//*[@id='...']` o simplemente el atributo id, Katalon lo soporta como Basic property).
3. Property = la columna "Tipo de locator" (id / class / css), Value = la columna "Valor".
4. Los scripts de `scripts/` llaman a `findTestObject('Page_SauceDemo/<Modulo>/<objeto>')` — ajustá la ruta si organizás las carpetas distinto.
