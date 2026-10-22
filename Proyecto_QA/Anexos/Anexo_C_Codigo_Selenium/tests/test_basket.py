"""Pruebas funcionales del módulo de Carrito de compras de OWASP Juice Shop.

Casos: TC-CAR-001 a TC-CAR-007 (ver Anexo A - plantilla 29119).
Cada prueba inicia sesión primero (el carrito requiere usuario autenticado).
"""
import pytest
from pages.login_page import LoginPage
from pages.basket_page import StorePage
from utils.config import TEST_EMAIL, TEST_PASSWORD

pytestmark = pytest.mark.basket


@pytest.fixture
def store(driver):
    """Inicia sesión, vacía el carrito y deja al usuario en la tienda."""
    login = LoginPage(driver).open()
    login.login(TEST_EMAIL, TEST_PASSWORD)
    assert login.is_logged_in(), "No se pudo iniciar sesión (precondición del carrito)"
    from pages.basket_page import BasketPage
    BasketPage(driver).empty()   # estado limpio para cantidades predecibles
    return StorePage(driver).open()


def test_TC_CAR_001_agregar_producto(store):
    """TC-CAR-001: agregar un producto al carrito."""
    store.add_first_product()
    basket = store.open_basket()
    assert basket.item_count() >= 1, "El producto no se agregó al carrito"


def test_TC_CAR_002_incrementar_cantidad(store):
    """TC-CAR-002: incrementar la cantidad de un producto."""
    store.add_first_product()
    basket = store.open_basket()
    inicial = basket.first_quantity()
    basket.increase_first(times=2)
    assert basket.first_quantity() == inicial + 2, "La cantidad no se incrementó correctamente"


def test_TC_CAR_003_disminuir_cantidad(store):
    """TC-CAR-003: disminuir la cantidad de un producto."""
    store.add_first_product()
    basket = store.open_basket()
    basket.increase_first(times=2)       # subir a 3
    actual = basket.first_quantity()
    basket.decrease_first(times=1)       # bajar a 2
    assert basket.first_quantity() == actual - 1, "La cantidad no disminuyó correctamente"


def test_TC_CAR_004_eliminar_producto(store):
    """TC-CAR-004: eliminar un producto del carrito."""
    store.add_first_product()
    basket = store.open_basket()
    antes = basket.item_count()
    basket.delete_first()
    assert basket.item_count() == antes - 1, "El producto no se eliminó del carrito"


def test_TC_CAR_005_total_varios_productos(store):
    """TC-CAR-005: el total se muestra con varios productos en el carrito."""
    store.add_product_by_index(0)
    store.add_product_by_index(1)
    basket = store.open_basket()
    assert basket.item_count() >= 2, "Deberían existir al menos dos líneas en el carrito"
    assert "¤" in basket.total_text() or ":" in basket.total_text(), \
        "No se muestra el total del carrito"


def test_TC_CAR_006_carrito_vacio(driver):
    """TC-CAR-006: estado de carrito vacío (sin filas de producto)."""
    login = LoginPage(driver).open()
    login.login(TEST_EMAIL, TEST_PASSWORD)
    assert login.is_logged_in()
    from pages.basket_page import BasketPage
    basket = BasketPage(driver).open()
    # vaciar si hubiera algo de ejecuciones previas
    while basket.item_count() > 0:
        basket.delete_first()
    assert basket.item_count() == 0, "El carrito debería estar vacío"


def test_TC_CAR_007_persistencia_carrito(store):
    """TC-CAR-007: el carrito persiste tras recargar la página."""
    store.add_first_product()
    basket = store.open_basket()
    antes = basket.item_count()
    store.driver.refresh()
    basket.open()
    assert basket.item_count() == antes, "El carrito no persistió tras recargar"
