# Pruebas Funcionales Automatizadas — OWASP Juice Shop

Proyecto de automatización en **Python + Selenium + pytest** para los módulos de
**Login** y **Carrito de compras** de OWASP Juice Shop v20.2.0.
Forma parte del trabajo del curso *Calidad y Pruebas de Software* (estructura ISO/IEC/IEEE 29119-3).

Los casos automatizados corresponden uno a uno con los del **Anexo A** (plantilla 29119):
`TC-LOG-001` … `TC-LOG-006` y `TC-CAR-001` … `TC-CAR-007`.

---

## 1. Requisitos previos

- **Python 3.10+** instalado.
- **Google Chrome** instalado (el driver se descarga solo con `webdriver-manager`).
- **OWASP Juice Shop corriendo** en `http://localhost:3000`.

Para levantar Juice Shop (en otra terminal):

```powershell
cd C:\Users\USUARIO\Desktop\juice_shop\juice-shop
npm start
```

o con Docker:

```powershell
docker run --rm -p 3000:3000 bkimminich/juice-shop
```

---

## 2. Instalación del proyecto de pruebas

```powershell
cd C:\Users\USUARIO\Desktop\juice_shop\Proyecto_QA\selenium-tests
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

---

## 3. Crear el usuario de prueba (una sola vez)

Las pruebas usan el usuario `qa.tester@juice.test` / `Test1234!`. Créalo así:

```powershell
python register_user.py
```

> Si prefieres otro usuario, define variables de entorno `JUICE_TEST_EMAIL`,
> `JUICE_TEST_PASSWORD` y `JUICE_SECURITY_ANSWER` antes de ejecutar.

---

## 4. Ejecutar las pruebas

Todas las pruebas:

```powershell
pytest
```

Solo login o solo carrito (por marcador):

```powershell
pytest -m login
pytest -m basket
```

Un caso específico:

```powershell
pytest tests/test_login.py::test_TC_LOG_001_login_valido
```

Sin abrir ventana del navegador (headless):

```powershell
set HEADLESS=1 && pytest
```

### Resultados y evidencias
- Reporte HTML: `reports/report.html` (se abre en el navegador).
- Capturas automáticas de los fallos: carpeta `evidencias/`.

> Sugerencia para el informe: ejecuta `pytest --html=reports/report.html` y usa ese
> reporte y las capturas como evidencia en la sección 6 del Informe Final y en el
> Test Execution Log del Anexo A.

---

## 5. Estructura del proyecto

```
selenium-tests/
├── pages/              # Page Object Model (selectores y acciones por página)
│   ├── base_page.py    # utilidades comunes (esperas, banners)
│   ├── login_page.py   # módulo de Login
│   ├── basket_page.py  # tienda + carrito
│   └── register_page.py
├── tests/
│   ├── test_login.py   # TC-LOG-001 .. 006
│   └── test_basket.py  # TC-CAR-001 .. 007
├── utils/config.py     # URL, usuario de prueba, tiempos de espera
├── conftest.py         # fixture del navegador + captura de evidencias
├── register_user.py    # crea el usuario de prueba
├── requirements.txt
├── pytest.ini
├── reports/            # reporte HTML
└── evidencias/         # capturas de los fallos
```

---

## 6. Gestión de defectos con Mantis (Docker)

Mantis Bug Tracker se usa para registrar y dar seguimiento a los defectos encontrados.
La forma más rápida de levantarlo es con Docker.

### 6.1. Levantar Mantis
Usa el `docker-compose.yml` que está en `../mantis/` (imagen `okainov/mantisbt` + MySQL):

```powershell
cd ..\mantis
docker compose up -d
```

Luego abre el instalador: **http://localhost:8989/admin/install.php**
- Deja los valores por defecto y pulsa **Install/Upgrade Database**.
- Si aparece el aviso *"Config File Exists but Database does not"*, ignóralo y continúa.
- Entra con usuario **administrator** / contraseña **root**.
- Como primer paso, crea tu propio usuario administrador y deshabilita el `administrator`.

> Nota: no existe una imagen oficial de Mantis en Docker Hub; `okainov/mantisbt`
> es una imagen de la comunidad, la más completa y mantenida.

### 6.2. Flujo de trabajo sugerido
1. Crea un **proyecto** llamado `Juice Shop - QA`.
2. Por cada prueba **fallida**, crea un *issue* con:
   - **Resumen**: ID del caso + descripción corta (p. ej. `TC-CAR-005 - Total incorrecto`).
   - **Severidad** y **Prioridad**.
   - **Pasos para reproducir** (copiar del caso en el Anexo A).
   - **Evidencia**: adjuntar la captura de `evidencias/`.
3. Da seguimiento al estado (nuevo → asignado → resuelto → cerrado).
4. Exporta los issues (CSV) para el **Anexo B** del informe.

> Alternativa ligera si no puedes usar Docker: crear los defectos en una hoja de
> cálculo con las mismas columnas (ID, severidad, prioridad, estado, evidencia).
```
