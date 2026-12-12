"""
Módulo: Login
Cubre: TC-001, TC-002, TC-003, TC-014 (ver testing-saucedemo.xlsx -> hoja 'Test Cases')
"""
from conftest import USERS
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage


def test_TC001_login_credenciales_validas(driver):
    """TC-001: Validar login con credenciales válidas."""
    login_page = LoginPage(driver)
    login_page.open_login_page()
    login_page.login(USERS["standard"]["username"], USERS["standard"]["password"])

    inventory_page = InventoryPage(driver)
    assert inventory_page.is_loaded(), "Se esperaba acceder al inventario tras un login válido"


def test_TC002_login_credenciales_invalidas(driver):
    """TC-002: Validar mensaje de error con credenciales inválidas."""
    login_page = LoginPage(driver)
    login_page.open_login_page()
    login_page.login("invalid_user", "invalid_password")

    error = login_page.get_error_message()
    assert "do not match any user" in error, f"Mensaje de error inesperado: {error}"


def test_TC003_login_campos_vacios(driver):
    """TC-003: Validar comportamiento con campos vacíos."""
    login_page = LoginPage(driver)
    login_page.open_login_page()
    login_page.login("", "")

    error = login_page.get_error_message()
    assert "Username is required" in error, f"Mensaje de error inesperado: {error}"


def test_TC014_login_usuario_bloqueado(driver):
    """TC-014: Validar login con usuario bloqueado (locked_out_user)."""
    login_page = LoginPage(driver)
    login_page.open_login_page()
    login_page.login(USERS["locked_out"]["username"], USERS["locked_out"]["password"])

    error = login_page.get_error_message()
    assert "has been locked out" in error, f"Mensaje de error inesperado: {error}"
