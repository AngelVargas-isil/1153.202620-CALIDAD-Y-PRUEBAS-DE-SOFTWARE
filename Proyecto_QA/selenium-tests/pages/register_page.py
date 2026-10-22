"""Page Object del registro (solo para crear el usuario de prueba)."""
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from .base_page import BasePage


class RegisterPage(BasePage):
    EMAIL = (By.ID, "emailControl")
    PASSWORD = (By.ID, "passwordControl")
    REPEAT = (By.ID, "repeatPasswordControl")
    SECURITY_SELECT = (By.CSS_SELECTOR, "mat-select[name='securityQuestion']")
    SECURITY_OPTION = (By.CSS_SELECTOR, "mat-option")
    SECURITY_ANSWER = (By.ID, "securityAnswerControl")
    REGISTER_BTN = (By.ID, "registerButton")

    def open(self):
        self.go_to("/#/register")
        self.dismiss_overlays()
        return self

    def register(self, email, password, answer="QA"):
        self.type(self.EMAIL, email)
        self.type(self.PASSWORD, password)
        self.type(self.REPEAT, password)
        # abrir el desplegable de pregunta de seguridad y elegir la primera.
        # Se usa js_click para evitar que el asterisco de 'requerido' intercepte el clic.
        self.js_click(self.SECURITY_SELECT)
        self.wait.until(EC.visibility_of_element_located(self.SECURITY_OPTION))
        self.driver.find_elements(*self.SECURITY_OPTION)[0].click()
        self.type(self.SECURITY_ANSWER, answer)
        self.click(self.REGISTER_BTN)
