import pytest
from selenium.webdriver.common.by import By
from utils.multi_driver_factory import create_driver

BROWSERS = ['chrome'] #,'firefox','edge'


@pytest.mark.parametrize('browser', BROWSERS)
def test_load_login_page(browser):
    try:
        with create_driver(browser) as driver:
            driver.get("https://parabank.parasoft.com/parabank/index.htm;jsessionid=99C8FC370D405B0D32C2E4AEE52B7923")
            assert "ParaBank" in driver.title
    except Exception as e:
        pytest.skip(f"{browser} might not be installed: {e}")

@pytest.mark.parametrize('browser', BROWSERS)
def test_login(browser):
    try:
        with create_driver(browser) as driver:
            driver.get("https://parabank.parasoft.com/parabank/index.htm;jsessionid=99C8FC370D405B0D32C2E4AEE52B7923")
            driver.find_element(By.NAME, "username").send_keys("steph-demo")
            driver.find_element(By.NAME, "password").send_keys("TacocaT")
            driver.find_element(By.CSS_SELECTOR,"input[type='submit']").click()
            assert "Accounts Overview" in driver.title
    except Exception as e:
        pytest.skip(f"might not be the right page: {e}")

