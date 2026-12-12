"""
Módulo: Cart
Cubre: TC-006, TC-007 (ver testing-saucedemo.xlsx -> hoja 'Test Cases')
"""
from conftest import USERS
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage

PRODUCT = "Sauce Labs Backpack"


def test_TC006_agregar_producto_carrito(driver):
    """TC-006: Validar agregado de productos al carrito."""
    login_page = LoginPage(driver)
    login_page.open_login_page()
    login_page.login(USERS["standard"]["username"], USERS["standard"]["password"])

    inventory_page = InventoryPage(driver)
    inventory_page.add_product_to_cart_by_name(PRODUCT)

    assert inventory_page.get_cart_badge_count() == "1", "El badge del carrito debería mostrar 1"

    inventory_page.open_cart()
    cart_page = CartPage(driver)
    assert PRODUCT in cart_page.get_cart_items(), "El producto agregado debería estar en el carrito"


def test_TC007_eliminar_producto_carrito(driver):
    """TC-007: Validar eliminación de productos del carrito."""
    login_page = LoginPage(driver)
    login_page.open_login_page()
    login_page.login(USERS["standard"]["username"], USERS["standard"]["password"])

    inventory_page = InventoryPage(driver)
    inventory_page.add_product_to_cart_by_name(PRODUCT)
    inventory_page.open_cart()

    cart_page = CartPage(driver)
    cart_page.remove_first_product()

    assert cart_page.is_cart_empty(), "El carrito debería quedar vacío tras remover el producto"
