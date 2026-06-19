from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class TestEditaSocioClubBolivar:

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
    # UTILIDAD PARA LLENAR CAMPOS POR LABEL
    # ─────────────────────────────────────────────
    def set_input(self, label_text, value):

        input_element = self.wait.until(
            EC.presence_of_element_located((
                By.XPATH,
                f"//label[contains(text(),'{label_text}')]/following-sibling::input"
            ))
        )

        self.driver.execute_script(
            "arguments[0].scrollIntoView(true);",
            input_element
        )

        self.driver.execute_script(
            "arguments[0].value = '';", 
            input_element
        )

        input_element.send_keys(value)

    # ─────────────────────────────────────────────
    # TEST EDITAR SOCIO
    # ─────────────────────────────────────────────
    def test_editar_socio(self):

        print(" TEST EDITAR SOCIO")

        # ───────── LOGIN ─────────
        self.driver.get(f"{self.base_url}/login")

        self.wait.until(
            EC.visibility_of_element_located((By.ID, "email"))
        ).send_keys(self.email)

        self.driver.find_element(By.ID, "password").send_keys(self.password)

        self.driver.find_element(By.XPATH, "//button[@type='submit']").click()

        self.wait.until(EC.url_contains("/dashboard"))
        print(" Login correcto")

        # ───────── LISTA SOCIOS ─────────
        self.driver.get(f"{self.base_url}/socios")

        print(" Lista de socios abierta")

        # ───────── CLICK EDITAR ─────────
        editar_btn = self.wait.until(
            EC.element_to_be_clickable((
                By.XPATH,
                "//a[contains(@href,'editar')]"
            ))
        )

        editar_btn.click()
        print(" Entrando a edición")

        self.wait.until(EC.url_contains("/editar"))

        # ───────── EDITAR CAMPOS ─────────
        print(" Editando campos del socio...")

        self.set_input("Nombres", "Juan Editado QA")
        self.set_input("Apellidos", "Automatizado Test")
        self.set_input("C.I", "99999999")

        print(" Datos modificados correctamente")

        # ───────── GUARDAR ─────────
        guardar = self.wait.until(
            EC.element_to_be_clickable((
                By.XPATH,
                "//button[@type='submit']"
            ))
        )

        self.driver.execute_script("arguments[0].click();", guardar)

        print(" Cambios guardados")

        # ───────── VALIDACIÓN FINAL ─────────
        self.wait.until(EC.url_contains("/socios"))

        assert "/socios" in self.driver.current_url

        print(" EDITAR SOCIO VALIDADO CORRECTAMENTE")
        
                # 8. EVIDENCIA FINAL
        # ─────────────────────────────
        self.driver.save_screenshot("Edita_socio_registrado.png")

        print("📸 Screenshot final guardado")
        print("🎯 TEST 5 COMPLETADO - EDITAR UN SOCIO")