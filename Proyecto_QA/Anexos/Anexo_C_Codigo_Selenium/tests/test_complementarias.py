"""Pruebas complementarias (sección 7 del informe).

Casos adicionales exploratorios y de valores límite para ampliar la cobertura
de los módulos de Login y Carrito. Casos: TC-LOG-007, TC-CAR-008, TC-CAR-009, TC-CAR-010.
"""
import pytest
from pages.login_page import LoginPage
from pages.basket_page import StorePage, BasketPage
from utils.config import TEST_EMAIL, TEST_PASSWORD

pytestmark = pytest.mark.complementaria


@pytest.fixture
def store(driver):
    """Inicia sesión, vacía el carrito y deja al usuario en la tienda."""
    login = LoginPage(driver).open()
    login.login(TEST_EMAIL, TEST_PASSWORD)
    assert login.is_logged_in(), "No se pudo iniciar sesión (precondición)"
    BasketPage(driver).empty()
    return StorePage(driver).open()


def test_TC_LOG_007_mantener_sesion(driver):
    """TC-LOG-007: iniciar sesión con la opción 'Mantener sesión' marcada.

    Técnica: prueba de flujo funcional. Verifica que el checkbox 'rememberMe'
    no impide un inicio de sesión correcto.
    """
    page = LoginPage(driver).open()
    page.check_remember_me()
    page.login(TEST_EMAIL, TEST_PASSWORD)
    assert page.is_logged_in(), "No se inició sesión con 'Mantener sesión' marcado"


def test_TC_CAR_008_mismo_producto_se_consolida(store):
    """TC-CAR-008: agregar el mismo producto dos veces.

    Técnica: prueba exploratoria. Comportamiento esperado de un carrito: el mismo
    producto no genera dos líneas, sino una sola con la cantidad acumulada (2).
    """
    store.add_first_product()
    store.add_first_product()          # mismo producto otra vez
    basket = store.open_basket()
    assert basket.item_count() == 1, "El mismo producto debería consolidarse en una sola línea"
    assert basket.first_quantity() == 2, "La cantidad de esa línea debería ser 2"


def test_TC_CAR_009_limite_inferior_cantidad(store):
    """TC-CAR-009: valor límite inferior de la cantidad.

    Técnica: análisis de valores límite. Con una unidad en el carrito, intentar
    disminuir no debería dejar la cantidad por debajo de 1 ni eliminar el producto
    de forma inesperada.
    """
    store.add_first_product()
    basket = store.open_basket()
    assert basket.first_quantity() == 1, "Precondición: debe haber 1 unidad"
    basket.decrease_first(times=1)     # intentar bajar por debajo de 1
    assert basket.item_count() >= 1, "El producto no debería desaparecer al intentar bajar de 1"
    assert basket.first_quantity() >= 1, "La cantidad no debería ser menor que 1"


def test_TC_CAR_010_varios_productos_distintos(store):
    """TC-CAR-010: agregar varios productos distintos.

    Técnica: partición de equivalencias. El carrito debe mantener una línea por
    cada producto distinto agregado.
    """
    store.add_product_by_index(0)
    store.add_product_by_index(1)
    store.add_product_by_index(2)
    basket = store.open_basket()
    assert basket.item_count() == 3, "Deberían existir 3 líneas de productos distintos"
