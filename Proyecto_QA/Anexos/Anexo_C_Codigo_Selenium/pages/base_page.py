"""Página base con utilidades comunes (patrón Page Object Model)."""
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
from selenium.common.exceptions import TimeoutException, NoSuchElementException

from utils.config import BASE_URL, EXPLICIT_WAIT


class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, EXPLICIT_WAIT)

    # ---- navegación ----
    def go_to(self, fragment=""):
        """Navega a una ruta de la SPA, p. ej. '/#/login'."""
        self.driver.get(f"{BASE_URL}{fragment}")

    # ---- interacción ----
    def click(self, locator):
        self.wait.until(EC.element_to_be_clickable(locator)).click()

    def scroll_into_view(self, element):
        self.driver.execute_script(
            "arguments[0].scrollIntoView({block:'center'});", element
        )

    def js_click(self, locator):
        """Clic vía JavaScript: evita el error 'click intercepted' de Angular Material."""
        el = self.wait.until(EC.presence_of_element_located(locator))
        self.scroll_into_view(el)
        self.driver.execute_script("arguments[0].click();", el)

    def type(self, locator, text):
        el = self.wait.until(EC.visibility_of_element_located(locator))
        el.clear()
        el.send_keys(text)

    def find(self, locator):
        return self.wait.until(EC.visibility_of_element_located(locator))

    def text_of(self, locator):
        return self.find(locator).text

    def is_present(self, locator, timeout=5):
        try:
            WebDriverWait(self.driver, timeout).until(
                EC.presence_of_element_located(locator)
            )
            return True
        except TimeoutException:
            return False

    def is_clickable(self, locator, timeout=5):
        try:
            WebDriverWait(self.driver, timeout).until(
                EC.element_to_be_clickable(locator)
            )
            return True
        except TimeoutException:
            return False

    # ---- banners que tapan la UI al iniciar ----
    def dismiss_overlays(self):
        """Cierra el banner de bienvenida y la barra de cookies si aparecen."""
        for locator in (
            (By.CSS_SELECTOR, "button[aria-label='Close Welcome Banner']"),
            (By.CSS_SELECTOR, "a.cc-btn.cc-dismiss"),
        ):
            try:
                if self.is_clickable(locator, timeout=4):
                    self.driver.find_element(*locator).click()
            except (NoSuchElementException, TimeoutException):
                pass
