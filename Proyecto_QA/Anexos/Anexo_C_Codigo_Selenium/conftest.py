"""Fixtures compartidas por las pruebas (configuración del navegador y evidencias)."""
import os
import datetime
import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

from utils.config import HEADLESS, SCREENSHOT_DIR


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
