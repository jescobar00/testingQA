from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class LoginPage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver,10)
        self.username_input = (By.ID, "username")
        self.password_input = (By.ID, "password")
        self.login_button = (By.ID, "login-button")

    def enterUsername(self, username):
        self.wait.until(
            EC.presence_of_element_located(self.username_input)
        ).send_keys(username)

    def enterPassword(self, password):
        self.wait.until(
            EC.presence_of_element_located(self.password_input)
        ).send_keys(password)

    def clickLoginButton(self):
        # self.driver.find_element(By.ID, "login-button").click()
        WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable(self.login_button)
        ).click()
    
    def getErrorMessage(self):
        texto_error = self.wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR,".error > h3")))
        return texto_error.text

    def login(self, username, password):
        self.enterUsername(username)
        self.enterPassword(password)
        self.clickLoginButton()