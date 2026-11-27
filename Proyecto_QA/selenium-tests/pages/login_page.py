"""Page Object del módulo de Login."""
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.action_chains import ActionChains
from .base_page import BasePage


class LoginPage(BasePage):
    EMAIL = (By.ID, "email")
    PASSWORD = (By.ID, "password")
    LOGIN_BTN = (By.ID, "loginButton")
    REMEMBER_ME = (By.ID, "rememberMe")
    ERROR_MSG = (By.CSS_SELECTOR, ".error")
    # Menú de cuenta (indica sesión iniciada / permite cerrar sesión)
    ACCOUNT_MENU = (By.ID, "navbarAccount")
    LOGOUT_BTN = (By.ID, "navbarLogoutButton")
    LOGIN_MENU_BTN = (By.ID, "navbarLoginButton")

    def open(self):
        self.go_to("/#/login")
        self.dismiss_overlays()
        return self

    def login(self, email, password):
        self.type(self.EMAIL, email)
        self.type(self.PASSWORD, password)
        self.click(self.LOGIN_BTN)

    def is_logged_in(self):
        """Hay sesión si el botón de logout está disponible en el menú de cuenta."""
        self.click(self.ACCOUNT_MENU)
        present = self.is_present(self.LOGOUT_BTN, timeout=6)
        # cerrar el menú con Escape (clicar <body> puede fallar con 'zero size')
        self._close_menu()
        return present

    def _close_menu(self):
        try:
            ActionChains(self.driver).send_keys(Keys.ESCAPE).perform()
        except Exception:
            pass

    def logout(self):
        self.click(self.ACCOUNT_MENU)
        self.click(self.LOGOUT_BTN)

    def check_remember_me(self):
        """Marca el checkbox 'Mantener sesión' (usa js_click por ser mat-checkbox)."""
        self.js_click(self.REMEMBER_ME)

    def login_button_enabled(self):
        return self.find(self.LOGIN_BTN).is_enabled()

    def error_text(self):
        return self.text_of(self.ERROR_MSG)
