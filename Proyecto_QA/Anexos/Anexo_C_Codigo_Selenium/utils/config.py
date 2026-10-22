"""Configuración central de las pruebas."""
import os

# URL base de la aplicación bajo prueba (Juice Shop local)
BASE_URL = os.environ.get("JUICE_SHOP_URL", "http://localhost:3000")

# Usuario de prueba (debe existir; crearlo con register_user.py si no existe)
TEST_EMAIL = os.environ.get("JUICE_TEST_EMAIL", "qa.tester@juice.test")
TEST_PASSWORD = os.environ.get("JUICE_TEST_PASSWORD", "Test1234!")
SECURITY_ANSWER = os.environ.get("JUICE_SECURITY_ANSWER", "QA")

# Tiempos de espera (segundos)
EXPLICIT_WAIT = 15

# Ejecutar sin ventana del navegador (headless). Poner "1" para CI.
HEADLESS = os.environ.get("HEADLESS", "0") == "1"

# Carpeta donde se guardan las capturas de evidencia
SCREENSHOT_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), "evidencias")
