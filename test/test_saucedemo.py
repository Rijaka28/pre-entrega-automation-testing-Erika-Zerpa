import pytest

@pytest.fixture
def drivers():
    # configuracion para consultar a selenium web driver

def test_loging():
    # Logeo del usuario con Username y Password validos

    # 1. Click al boton de login
    # 2. Redirija a la pagina de inventarioJ
    # 3. Verificar el titulo de la pagina ("Ventanita")

def test_catalogo():
    # Logeo del usuario con Username y Password validos
    # 1. Click al boton de login
    # 2. Podamos corroboar el titulo pero del HTML
    # 3. Comprobar si existen productos en la pagina visible (len())


def test_carrito():
    # Logeo del usuario con Username y Password validos
    # 1. Click al boton de login
    # 2. Llevarme a la pagina de carrito de compras
    # 3. Incremento de carrito al agregar un producto
    # 4. Comprabar que el producto correcto aparezca en el carrito

