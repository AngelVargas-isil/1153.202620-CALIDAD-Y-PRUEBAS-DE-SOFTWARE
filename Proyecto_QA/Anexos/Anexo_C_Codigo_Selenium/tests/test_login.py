"""Pruebas funcionales del módulo de Login de OWASP Juice Shop.

Casos: TC-LOG-001 a TC-LOG-006 (ver Anexo A - plantilla 29119).
Requiere que el usuario de prueba exista (ejecutar register_user.py una vez).
"""
import pytest
from pages.login_page import LoginPage
from utils.config import TEST_EMAIL, TEST_PASSWORD

pytestmark = pytest.mark.login


def test_TC_LOG_001_login_valido(driver):
    """TC-LOG-001: inicio de sesión con credenciales válidas."""
    page = LoginPage(driver).open()
    page.login(TEST_EMAIL, TEST_PASSWORD)
    assert page.is_logged_in(), "No se inició sesión con credenciales válidas"


def test_TC_LOG_002_password_incorrecta(driver):
    """TC-LOG-002: rechazo de contraseña incorrecta."""
    page = LoginPage(driver).open()
    page.login(TEST_EMAIL, "claveMala")
    assert page.is_present(page.ERROR_MSG), "No se mostró mensaje de error"
    assert not page.is_present(page.LOGOUT_BTN, timeout=3), "La sesión no debería iniciarse"


def test_TC_LOG_003_email_no_registrado(driver):
    """TC-LOG-003: email no registrado."""
    page = LoginPage(driver).open()
    page.login("noexiste@juice.test", TEST_PASSWORD)
    assert page.is_present(page.ERROR_MSG), "Debe mostrarse un error de credenciales"


def test_TC_LOG_004_campos_vacios(driver):
    """TC-LOG-004: el botón de login permanece deshabilitado con campos vacíos."""
    page = LoginPage(driver).open()
    assert not page.login_button_enabled(), "El botón 'Log in' no debería estar habilitado"


@pytest.mark.xfail(
    reason="DEF-LOG-005 (defecto menor): el login de Juice Shop NO valida el formato "
           "del email; solo exige que el campo no esté vacío. El registro sí lo valida, "
           "por lo que existe una inconsistencia. Fallo esperado y documentado.",
    strict=False,
)
def test_TC_LOG_005_email_formato_invalido(driver):
    """TC-LOG-005: el formulario debería rechazar un email con formato inválido.

    Comportamiento esperado (ideal): el botón de login permanece deshabilitado.
    Comportamiento real: el botón se habilita igual -> ver defecto DEF-LOG-005.
    """
    page = LoginPage(driver).open()
    page.type(page.EMAIL, "correo-invalido")
    page.type(page.PASSWORD, TEST_PASSWORD)
    assert not page.login_button_enabled(), "El email con formato inválido no debe permitir login"


def test_TC_LOG_006_logout(driver):
    """TC-LOG-006: cierre de sesión."""
    page = LoginPage(driver).open()
    page.login(TEST_EMAIL, TEST_PASSWORD)
    assert page.is_logged_in(), "Precondición: debe haber sesión antes de cerrarla"
    page.logout()
    # tras el logout, debe reaparecer la opción de iniciar sesión
    page.click(page.ACCOUNT_MENU)
    assert page.is_present(page.LOGIN_MENU_BTN, timeout=6), "No se cerró la sesión correctamente"
