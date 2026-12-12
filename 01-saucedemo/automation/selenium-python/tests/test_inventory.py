"""
Módulo: Inventory
Cubre: TC-004 (ver testing-saucedemo.xlsx -> hoja 'Test Cases')
"""
from conftest import USERS
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage


def test_TC004_visualizacion_productos(driver):
    """TC-004: Validar visualización correcta de productos con standard_user."""
    login_page = LoginPage(driver)
    login_page.open_login_page()
    login_page.login(USERS["standard"]["username"], USERS["standard"]["password"])

    inventory_page = InventoryPage(driver)
    assert inventory_page.get_products_count() == 6, "Se esperaban 6 productos en el catálogo"

    names = inventory_page.get_product_names()
    assert all(name.strip() != "" for name in names), "Todos los productos deben tener nombre visible"
