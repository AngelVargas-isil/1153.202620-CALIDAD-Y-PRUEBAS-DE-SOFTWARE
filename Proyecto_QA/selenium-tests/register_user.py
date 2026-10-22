"""Crea el usuario de prueba en Juice Shop. Ejecutar UNA sola vez antes de las pruebas.

Uso:
    python register_user.py
"""
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

from pages.register_page import RegisterPage
from pages.login_page import LoginPage
from utils.config import TEST_EMAIL, TEST_PASSWORD, SECURITY_ANSWER


def main():
    options = Options()
    options.add_argument("--window-size=1366,900")
    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)
    try:
        RegisterPage(driver).open().register(TEST_EMAIL, TEST_PASSWORD, SECURITY_ANSWER)
        print(f"Usuario registrado (o intento enviado): {TEST_EMAIL}")
        # verificación rápida: intentar login
        login = LoginPage(driver).open()
        login.login(TEST_EMAIL, TEST_PASSWORD)
        if login.is_logged_in():
            print("Verificación OK: el usuario puede iniciar sesión.")
        else:
            print("Aviso: no se pudo verificar el login (puede que el usuario ya existiera).")
    finally:
        driver.quit()


if __name__ == "__main__":
    main()
