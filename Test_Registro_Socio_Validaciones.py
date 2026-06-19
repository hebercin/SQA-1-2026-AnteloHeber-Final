from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time


class TestRegistroSocioValidaciones:

    def setup_method(self):
        self.driver = webdriver.Chrome()
        self.driver.maximize_window()
        self.wait = WebDriverWait(self.driver, 20)
        self.base_url = "http://127.0.0.1:8000"

        self.email = "clubbolivardevs@gmail.com"
        self.password = "Bolivar123@"

    def teardown_method(self):
        self.driver.quit()

    # ─────────────────────────────────────────────
    # TEST VALIDACIONES
    # ─────────────────────────────────────────────
    def test_validaciones_registro_socio(self):

        print("\n INICIO TEST VALIDACIONES REGISTRO SOCIO")

        # ─────────────────────────────
        # LOGIN
        # ─────────────────────────────
        self.driver.get(f"{self.base_url}/login")

        self.wait.until(
            EC.visibility_of_element_located((By.ID, "email"))
        ).send_keys(self.email)

        self.driver.find_element(By.ID, "password").send_keys(self.password)

        self.driver.find_element(By.XPATH, "//button[@type='submit']").click()

        self.wait.until(EC.url_contains("/dashboard"))

        print(" Login correcto")

        # ─────────────────────────────
        # IR A REGISTRO
        # ─────────────────────────────
        self.driver.get(f"{self.base_url}/socios/registrar")

        print(" Abriendo formulario")

        time.sleep(2)

        # ─────────────────────────────
        # CASO 1: CI INVÁLIDO
        # ─────────────────────────────
        ci = self.driver.find_elements(By.CSS_SELECTOR, "input")[2]
        ci.send_keys("12")

        print(" CI inválido ingresado")

        time.sleep(1)

        # ─────────────────────────────
        # CASO 2: PASSWORDS NO COINCIDEN
        # ─────────────────────────────
        inputs = self.driver.find_elements(By.CSS_SELECTOR, "input")

        inputs[4].send_keys("Test1234@")  # password
        inputs[5].send_keys("Otro1234@")  # confirmación

        print(" Passwords no coinciden")

        # ─────────────────────────────
        # CASO 3: EMAIL INVALIDO
        # ─────────────────────────────
        inputs[3].clear()
        inputs[3].send_keys("correo_invalido")

        print(" Email inválido ingresado")

        # ─────────────────────────────
        # VALIDAR QUE BOTÓN ESTÉ DESHABILITADO
        # ─────────────────────────────
        boton = self.driver.find_element(By.XPATH, "//button[@type='submit']")

        disabled = boton.get_attribute("disabled")

        print(f" Estado botón: {disabled}")

        assert disabled is not None

        print(" Validaciones detectadas correctamente")

        # ─────────────────────────────
        # EVIDENCIA
        # ─────────────────────────────
        self.driver.save_screenshot("validaciones_registro_socio.png")

        print(" Screenshot guardado")

        print(" TEST VALIDACIONES COMPLETADO")