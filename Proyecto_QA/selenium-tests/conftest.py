"""Fixtures compartidas por las pruebas (configuración del navegador y evidencias)."""
import os
import datetime
import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

from utils.config import HEADLESS, SCREENSHOT_DIR, TEST_EMAIL, TEST_PASSWORD, SECURITY_ANSWER


@pytest.fixture(scope="session", autouse=True)
def ensure_test_user():
    """Garantiza que el usuario de prueba exista antes de correr la suite.

    Juice Shop reinicia su base de datos en cada 'npm start', por lo que el usuario
    registrado se pierde al reiniciar la app. Este fixture lo vuelve a crear de forma
    automática (si ya existe, el intento simplemente se ignora)."""
    from pages.register_page import RegisterPage
    from pages.login_page import LoginPage
    options = Options()
    options.add_argument("--headless=new")
    options.add_argument("--window-size=1366,900")
    options.add_argument("--disable-gpu")
    options.add_argument("--no-sandbox")
    drv = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)
    try:
        RegisterPage(drv).open().register(TEST_EMAIL, TEST_PASSWORD, SECURITY_ANSWER)
    except Exception:
        pass  # el usuario probablemente ya existía; no es un problema
    finally:
        drv.quit()
    yield


@pytest.fixture
def driver():
    """Crea y cierra el navegador Chrome para cada prueba."""
    options = Options()
    if HEADLESS:
        options.add_argument("--headless=new")
    options.add_argument("--window-size=1366,900")
    options.add_argument("--disable-gpu")
    options.add_argument("--no-sandbox")
    drv = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)
    drv.implicitly_wait(2)
    yield drv
    drv.quit()


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """Captura una pantalla de CADA prueba (pase o falle) como evidencia."""
    outcome = yield
    report = outcome.get_result()
    if report.when != "call":
        return
    # Determinar el estado para nombrar la captura
    if getattr(report, "wasxfail", None) is not None or report.outcome == "skipped":
        status = "XFAIL"
    elif report.failed:
        status = "FALLO"
    else:
        status = "OK"
    drv = item.funcargs.get("driver")
    if drv is not None:
        os.makedirs(SCREENSHOT_DIR, exist_ok=True)
        ts = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
        name = f"{status}_{item.name}_{ts}.png"
        try:
            drv.save_screenshot(os.path.join(SCREENSHOT_DIR, name))
        except Exception:
            pass
