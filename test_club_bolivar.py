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

    def teardown_method(self):
        self.driver.quit()

    def test_login_exitoso(self):

        self.driver.get(f"{self.base_url}/login")

        self.wait.until(
            EC.visibility_of_element_located((By.ID, "email"))
        ).send_keys("clubbolivardevs@gmail.com")

        self.driver.find_element(
            By.ID,
            "password"
        ).send_keys("Bolivar123@")

        self.driver.find_element(
            By.XPATH,
            "//button[@type='submit']"
        ).click()

        self.wait.until(
            EC.url_contains("/dashboard")
        )

        actual = self.driver.current_url

        print(f"URL ACTUAL: {actual}")

        assert "/dashboard" in actual