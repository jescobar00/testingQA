from pages.login_page import LoginPage
import pytest
from utils.logger import logger
from utils.reader import Reader

@pytest.mark.flaky(reruns=2, reruns_delay=5)
@pytest.mark.parametrize("data", Reader.readUsersCSV())
def test_login(driver, data):
    try:
        logger.info(f"Starting test_login with data: {data}")
        objLoginPage = LoginPage(driver)
        
        driver.get("https://www.saucedemo.com/")
        logger.info("Opened the login page")
        
        objLoginPage.login(data["username"], data["password"])
        
        if(data["isValidUser"] == "True"):
            assert "/inventory.html" in driver.current_url
            logger.info("Login successful")
        elif data["isValidUser"] == "False":
            error = objLoginPage.getErrorMessage()
            assert "Epic sad" in error
            assert "Epic sadface" in error
            logger.info("Test for error message completed successfully, error message: " + error)
        
            logger.info("test_login completed successfully")
    except Exception:
        logger.exception("Error durante la prueba de login")
        raise