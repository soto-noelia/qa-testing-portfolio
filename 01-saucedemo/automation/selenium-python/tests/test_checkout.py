"""
Módulo: Checkout
Cubre: TC-008, TC-010, TC-020 (ver testing-saucedemo.xlsx -> hoja 'Test Cases')
"""
from conftest import USERS
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage


def _login_and_add_products(driver, products):
    login_page = LoginPage(driver)
    login_page.open_login_page()
    login_page.login(USERS["standard"]["username"], USERS["standard"]["password"])

    inventory_page = InventoryPage(driver)
    for product in products:
        inventory_page.add_product_to_cart_by_name(product)
    inventory_page.open_cart()
    return inventory_page


def test_TC008_checkout_campos_obligatorios(driver):
    """TC-008: Validar campos obligatorios del checkout."""
    _login_and_add_products(driver, ["Sauce Labs Backpack"])

    cart_page = CartPage(driver)
    cart_page.click_checkout()

    checkout_page = CheckoutPage(driver)
    checkout_page.click_continue()  # dejamos todos los campos vacíos a propósito

    error = checkout_page.get_error_message()
    assert "First Name is required" in error, f"Mensaje de error inesperado: {error}"


def test_TC010_finalizar_compra_exitosa(driver):
    """TC-010: Validar finalización exitosa de compra."""
    _login_and_add_products(driver, ["Sauce Labs Backpack"])

    cart_page = CartPage(driver)
    cart_page.click_checkout()

    checkout_page = CheckoutPage(driver)
    checkout_page.fill_checkout_info("Noelia", "QA", "5000")
    checkout_page.click_continue()
    checkout_page.click_finish()

    confirmation = checkout_page.get_confirmation_message()
    assert "Thank you for your order" in confirmation, f"Mensaje de confirmación inesperado: {confirmation}"


def test_TC020_finalizar_compra_multiples_productos(driver):
    """TC-020: Validar finalización de compra con múltiples productos."""
    _login_and_add_products(driver, ["Sauce Labs Backpack", "Sauce Labs Bike Light"])

    cart_page = CartPage(driver)
    cart_page.click_checkout()

    checkout_page = CheckoutPage(driver)
    checkout_page.fill_checkout_info("Noelia", "QA", "5000")
    checkout_page.click_continue()

    total = checkout_page.get_summary_total()
    assert "Total" in total, f"No se encontró el total del resumen: {total}"

    checkout_page.click_finish()
    confirmation = checkout_page.get_confirmation_message()
    assert "Thank you for your order" in confirmation, f"Mensaje de confirmación inesperado: {confirmation}"
