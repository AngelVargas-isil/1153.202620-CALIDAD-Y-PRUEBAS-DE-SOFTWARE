"""Page Objects de la tienda y el carrito de compras."""
import time
from selenium.webdriver.common.by import By
from selenium.common.exceptions import StaleElementReferenceException
from .base_page import BasePage


class StorePage(BasePage):
    """Página principal con el catálogo de productos."""
    ADD_TO_BASKET_BTNS = (By.CSS_SELECTOR, "button.btn-basket")
    BASKET_NAV = (By.CSS_SELECTOR, "button[aria-label='Show the shopping cart']")
    SNACKBAR = (By.CSS_SELECTOR, "simple-snack-bar, mat-snack-bar-container")

    def open(self):
        self.go_to("/#/search")
        self.dismiss_overlays()
        return self

    def _wait_add_confirmation(self):
        """Espera la confirmación de 'agregado al carrito' para que los clics
        consecutivos sobre el mismo producto se registren correctamente."""
        try:
            # esperar a que aparezca el mensaje de confirmación (snackbar)...
            self.wait.until(lambda d: d.find_elements(*self.SNACKBAR))
            # ...y a que desaparezca, para dejar la UI estable
            end = time.time() + 6
            while time.time() < end and self.driver.find_elements(*self.SNACKBAR):
                time.sleep(0.3)
        except Exception:
            time.sleep(1.2)  # respaldo si no se detecta el snackbar

    def add_first_product(self):
        """Agrega el primer producto visible al carrito."""
        self.wait.until(lambda d: len(d.find_elements(*self.ADD_TO_BASKET_BTNS)) > 0)
        self.driver.find_elements(*self.ADD_TO_BASKET_BTNS)[0].click()
        self._wait_add_confirmation()

    def add_product_by_index(self, index):
        self.wait.until(lambda d: len(d.find_elements(*self.ADD_TO_BASKET_BTNS)) > index)
        self.driver.find_elements(*self.ADD_TO_BASKET_BTNS)[index].click()
        self._wait_add_confirmation()

    def open_basket(self):
        self.click(self.BASKET_NAV)
        return BasketPage(self.driver)


class BasketPage(BasePage):
    """Página del carrito (/#/basket)."""
    ROWS = (By.CSS_SELECTOR, "mat-row")
    QUANTITIES = (By.CSS_SELECTOR, "mat-cell.mat-column-quantity span.cell-initial-font")
    # FontAwesome está en modo SVG: el <i> se convierte en <svg>, por eso se usa * (no 'i').
    INC_BTNS = (By.XPATH, "//button[.//*[contains(@class,'fa-plus-square')]]")
    DEC_BTNS = (By.XPATH, "//button[.//*[contains(@class,'fa-minus-square')]]")
    DEL_BTNS = (By.XPATH, "//button[.//*[contains(@class,'fa-trash-alt')]]")
    TOTAL_PRICE = (By.ID, "price")
    CHECKOUT_BTN = (By.ID, "checkoutButton")

    def open(self):
        self.go_to("/#/basket")
        self.dismiss_overlays()
        return self

    # ---- lecturas resistentes a 'stale' (Angular re-renderiza la tabla) ----
    def item_count(self):
        for _ in range(3):
            try:
                return len(self.driver.find_elements(*self.ROWS))
            except StaleElementReferenceException:
                time.sleep(0.3)
        return len(self.driver.find_elements(*self.ROWS))

    def quantities(self):
        for _ in range(3):
            try:
                return [int(e.text.strip())
                        for e in self.driver.find_elements(*self.QUANTITIES)
                        if e.text.strip()]
            except StaleElementReferenceException:
                time.sleep(0.3)
        return []

    def first_quantity(self):
        q = self.quantities()
        return q[0] if q else 0

    # ---- clic re-buscando el elemento para evitar 'stale element' ----
    def _click_icon(self, locator):
        for _ in range(4):
            try:
                els = self.driver.find_elements(*locator)
                if els:
                    els[0].click()
                    return True
            except StaleElementReferenceException:
                pass
            time.sleep(0.4)
        return False

    def _wait_until(self, predicate, timeout=12):
        end = time.time() + timeout
        while time.time() < end:
            try:
                if predicate():
                    return True
            except StaleElementReferenceException:
                pass
            time.sleep(0.3)
        return False

    def increase_first(self, times=1):
        for _ in range(times):
            before = self.first_quantity()
            self._click_icon(self.INC_BTNS)
            # esperar a que la cantidad realmente suba (actualización asíncrona)
            self._wait_until(lambda: self.first_quantity() > before)

    def decrease_first(self, times=1):
        for _ in range(times):
            before = self.first_quantity()
            self._click_icon(self.DEC_BTNS)
            self._wait_until(lambda: self.first_quantity() < before)

    def delete_first(self):
        before = self.item_count()
        self._click_icon(self.DEL_BTNS)
        # esperar a que el número de líneas baje
        self._wait_until(lambda: self.item_count() < before)

    def empty(self):
        """Vacía el carrito eliminando todas las líneas (deja un estado limpio)."""
        self.open()
        guard = 0
        while self.item_count() > 0 and guard < 20:
            self.delete_first()
            guard += 1

    def total_text(self):
        return self.text_of(self.TOTAL_PRICE)
