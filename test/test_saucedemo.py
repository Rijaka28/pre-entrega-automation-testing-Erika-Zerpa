import pytest
import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__),'..')))

from selenium.webdriver.common.by import By
from utils.helpers import login_saucedemo, get_driver

@pytest.fixture     # Indica que es una configuracion previa al test y se ejecuta antes del test.
def driver():
    # configuracion para consultar a selenium web driver
    driver = get_driver()
    yield driver
    driver.quit()

def test_login(driver):
    """Test successful login and product page load."""
    login_saucedemo(driver)
    
    # Verificar que estamos en la página de productos
    assert driver.current_url == "https://www.saucedemo.com/inventory.html"
    
    # Verificar que hay productos listados
    products = driver.find_elements(By.CLASS_NAME, "inventory_item")
    assert len(products) > 0, "No se encontraron productos en la página"
    # Logeo del usuario con Username y Password validos

    # 1. Click al boton de login
    # 2. Redirija a la pagina de inventarioJ
    # 3. Verificar el titulo de la pagina ("Ventanita")

#def test_catalogo():
    # Logeo del usuario con Username y Password validos
    # 1. Click al boton de login
    # 2. Podamos corroboar el titulo pero del HTML
    # 3. Comprobar si existen productos en la pagina visible (len())


#def test_carrito():
    # Logeo del usuario con Username y Password validos
    # 1. Click al boton de login
    # 2. Llevarme a la pagina de carrito de compras
    # 3. Incremento de carrito al agregar un producto
    # 4. Comprabar que el producto correcto aparezca en el carrito

