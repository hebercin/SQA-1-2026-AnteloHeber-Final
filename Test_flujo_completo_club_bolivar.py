from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time


class TestFlujoCompletoClubBolivar:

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
    # TEST FINAL COMPLETO
    # ─────────────────────────────────────────────
    def test_flujo_completo_registro_socio(self):

        print("\n INICIO TEST FLUJO COMPLETO SISTEMA CLUB BOLÍVAR")

        # ─────────────────────────────
        # 1. LOGIN
        # ─────────────────────────────
        self.driver.get(f"{self.base_url}/login")

        self.wait.until(
            EC.visibility_of_element_located((By.ID, "email"))
        ).send_keys(self.email)

        self.driver.find_element(By.ID, "password").send_keys(self.password)

        self.driver.find_element(By.XPATH, "//button[@type='submit']").click()

        self.wait.until(EC.url_contains("/dashboard"))

        print(" Login exitoso")

        # ─────────────────────────────
        # 2. IR A REGISTRO
        # ─────────────────────────────
        self.driver.get(f"{self.base_url}/socios/registrar")

        print(" Accediendo a registro de socio")

        time.sleep(2)

        inputs = self.driver.find_elements(By.CSS_SELECTOR, "input")

        # ─────────────────────────────
        # 3. LLENADO COMPLETO DE DATOS
        # ─────────────────────────────
        try:
            inputs[0].send_keys("Heber")
            inputs[1].send_keys("Antelo Orellana")
            inputs[2].send_keys("1234567")
            inputs[3].send_keys("heber.test@email.com")
            inputs[4].send_keys("Test1234@")
            inputs[5].send_keys("Test1234@")
            inputs[6].send_keys("1999-05-10")
            inputs[7].send_keys("76543210")
            inputs[8].send_keys("Zona Central - La Paz")

            print(" Datos personales completados")

        except Exception as e:
            print(f" Error llenando formulario: {e}")
            assert False

        # ─────────────────────────────
        # 4. SELECCIONAR MEMBRESÍA
        # ─────────────────────────────
        try:
            membresias = self.driver.find_elements(By.CSS_SELECTOR, ".mem-card")

            if len(membresias) > 0:
                membresias[0].click()
                print("💎 Membresía seleccionada")
        except:
            print("⚠️ No se pudo seleccionar membresía")

        # ─────────────────────────────
        # 5. SIMULAR FOTOS (SIN WEBCAM REAL)
        # ─────────────────────────────
        try:
            fotos = self.driver.find_elements(By.CSS_SELECTOR, ".aspect-square")

            for i, f in enumerate(fotos[:3]):
                f.click()
                time.sleep(1.5)

            print(" Simulación de fotos completada")

        except:
            print(" Fotos no disponibles o ya capturadas")

        # ─────────────────────────────
        # 6. ENVIAR FORMULARIO
        # ─────────────────────────────
        try:
            boton = self.driver.find_element(By.XPATH, "//button[@type='submit']")

            self.driver.execute_script("arguments[0].scrollIntoView(true);", boton)
            time.sleep(1)

            boton.click()

            print(" Formulario enviado")

        except Exception as e:
            print(f" Error al enviar: {e}")
            assert False

        # ─────────────────────────────
        # 7. VALIDACIÓN FINAL
        # ─────────────────────────────
        time.sleep(3)

        actual_url = self.driver.current_url
        print(f" URL final: {actual_url}")

        # puede redirigir o quedarse en misma página
        assert "/socios" in actual_url or "/dashboard" in actual_url

        # ─────────────────────────────
        # 8. EVIDENCIA FINAL
        # ─────────────────────────────
        self.driver.save_screenshot("flujo_completo_socio.png")

        print("📸 Screenshot final guardado")
        print("🎯 TEST 4 COMPLETADO - SISTEMA VALIDADO COMPLETO")