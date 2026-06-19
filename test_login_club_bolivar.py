from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class TestClubBolivar:

    def setup_method(self):
        self.driver = webdriver.Chrome()
        self.driver.maximize_window()

        self.base_url = "http://127.0.0.1:8000"
        self.wait = WebDriverWait(self.driver, 20)

        self.user_ok = "clubbolivardevs@gmail.com"
        self.pass_ok = "Bolivar123@"
        self.pass_wrong = "123456"

        print("\n INICIO TEST AUTENTICACIÓN COMPLETA")

    def teardown_method(self):
        print("🧹 FIN DEL TEST - cerrando navegador\n")
        self.driver.quit()

    # ─────────────────────────────────────────────
    # TEST COMBINADO: LOGIN FALLIDO + EXITOSO
    # ─────────────────────────────────────────────
    def test_login_completo(self):

        self.driver.get(f"{self.base_url}/login")

        print("🔐 PASO 1: Intento de login INCORRECTO")

        # ── LOGIN FALLIDO ──
        self.wait.until(
            EC.visibility_of_element_located((By.ID, "email"))
        ).send_keys(self.user_ok)


        self.driver.find_element(By.ID, "password").send_keys(self.pass_wrong)

        self.driver.find_element(By.XPATH, "//button[@type='submit']").click()

        # buscar mensaje de error
        try:
            error = self.wait.until(
                EC.visibility_of_element_located(
                   (By.XPATH, "//span[contains(@class,'lb-error')]")
                )
            ).text

            print(f" ERROR CAPTURADO: {error}")

            assert (
                "credenciales" in error.lower()
                or "error" in error.lower()
                or "incorrect" in error.lower()
            )

            print(" Login fallido validado correctamente")

        except Exception:
            print(" No se encontró mensaje de error (fallo esperado no mostrado)")
            assert False

        # ───────────────────────────────────────
        # LIMPIAR FORMULARIO
        # ───────────────────────────────────────
        self.driver.get(f"{self.base_url}/login")

        print("\n PASO 2: Intento de login CORRECTO")

        # ── LOGIN EXITOSO ──
        self.wait.until(
            EC.visibility_of_element_located((By.ID, "email"))
        ).send_keys(self.user_ok)

        self.driver.find_element(By.ID, "password").send_keys(self.pass_ok)

        self.driver.find_element(By.XPATH, "//button[@type='submit']").click()

        # esperar redirección
        self.wait.until(EC.url_contains("/dashboard"))

        actual = self.driver.current_url

        print(f" URL FINAL: {actual}")

        assert "/dashboard" in actual

        print(" Login exitoso validado correctamente")