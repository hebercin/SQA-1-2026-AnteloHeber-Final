from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time


class TestRegistroSocioDatosReales:

    def setup_method(self):
        self.driver = webdriver.Chrome()
        self.driver.maximize_window()
        self.wait = WebDriverWait(self.driver, 20)
        self.base_url = "http://127.0.0.1:8000"

        self.email = "clubbolivardevs@gmail.com"
        self.password = "Bolivar123@"

    def teardown_method(self):
        self.driver.quit()

    def test_registro_con_datos_reales(self):

        print("\n INICIO TEST REGISTRO CON DATOS REALES")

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
        # IR A REGISTRO SOCIO
        # ─────────────────────────────
        self.driver.get(f"{self.base_url}/socios/registrar")

        print(" Abriendo formulario")

        # ─────────────────────────────
        # LLENAR CAMPOS
        # ─────────────────────────────
        def fill(index, value):
            inputs = self.driver.find_elements(By.CSS_SELECTOR, "input")
            inputs[index].clear()
            inputs[index].send_keys(value)

        time.sleep(2)

        # Orden según tu formulario React
        fill(0, "Heber")
        fill(1, "Antelo Orellana")
        fill(2, "1234567")
        fill(3, "heber.test@email.com")
        fill(4, "Test1234@")
        fill(5, "Test1234@")
        fill(6, "1999-05-10")
        fill(7, "76543210")
        fill(8, "La Paz - Bolivia")

        print(" Datos personales llenados")

        # ─────────────────────────────
        # SELECCIONAR MEMBRESÍA
        # ─────────────────────────────
        membresia = self.driver.find_elements(By.CSS_SELECTOR, ".mem-card")

        if membresia:
            membresia[0].click()  # Celeste
            print(" Membresía seleccionada")

        # ─────────────────────────────
        # VALIDAR BOTÓN
        # ─────────────────────────────
        boton = self.driver.find_element(By.XPATH, "//button[@type='submit']")

        assert boton.is_displayed()

        print(" Botón visible")

        # ─────────────────────────────
        # SCREENSHOT
        # ─────────────────────────────
        self.driver.save_screenshot("registro_socio_datos_reales.png")

        print(" Screenshot guardado")

        print(" TEST COMPLETADO CON DATOS REALES")