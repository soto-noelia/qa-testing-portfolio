import os
import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options


@pytest.fixture
def driver():
    """
    Fixture que crea y destruye el WebDriver de Chrome para cada test.
    Corre en modo headless por defecto. Para ver el navegador en pantalla,
    seteá la variable de entorno HEADLESS=false antes de correr pytest.
    """
    options = Options()
    if os.getenv("HEADLESS", "true").lower() != "false":
        options.add_argument("--headless=new")
    options.add_argument("--window-size=1400,900")
    options.add_argument("--disable-gpu")
    options.add_argument("--no-sandbox")

    drv = webdriver.Chrome(options=options)
    drv.implicitly_wait(0)  # los waits explícitos viven en BasePage
    yield drv
    drv.quit()


# Credenciales de usuarios de prueba de SauceDemo, centralizadas para
# que los tests no tengan strings mágicos repetidos.
USERS = {
    "standard": {"username": "standard_user", "password": "secret_sauce"},
    "locked_out": {"username": "locked_out_user", "password": "secret_sauce"},
    "problem": {"username": "problem_user", "password": "secret_sauce"},
    "performance_glitch": {"username": "performance_glitch_user", "password": "secret_sauce"},
}
