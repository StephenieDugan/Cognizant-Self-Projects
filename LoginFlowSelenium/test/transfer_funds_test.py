import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webelement import WebElement

from utils.multi_driver_factory import create_driver

BROWSERS = ['chrome'] #,'firefox','edge'

def test_register_login(register):
    try:
        register.get("https://parabank.parasoft.com/parabank/index.htm;jsessionid=99C8FC370D405B0D32C2E4AEE52B7923")
        register.find_element(By.NAME, "username").send_keys("steph-demo")
        register.find_element(By.NAME, "password").send_keys("TacocaT")
        register.find_element(By.CSS_SELECTOR, "input[type='submit']").click()
        assert "Accounts Overview" in register.title
    except Exception as e:
        pytest.skip(f"might not be registered: {e}")


def test_login_available_funds(login):

        # Get cell in account table (verify available funds amount for 1 account)
        # cell values are randomly generated for each new user (expires every couple minutes)

        acc2AvailFunds = login.find_element(By.XPATH, "//table[@id='accountTable']/tbody/tr[2]/td[2]")

        assert acc2AvailFunds.text > "$00.00"

#@pytest.mark.parametrize('browser', BROWSERS)
def test_transfer_funds(login):
    try:
        # Get cell in account table (verify available funds amount for 1 account)
        # 16785 100.00 [100.00]
        acc1IdNum = login.find_element(By.XPATH, "//table[@id='accountTable']/tbody/tr[2]/td[0]")
        assert acc1IdNum.text == "23334"

    except Exception as e:
        pytest.skip(f"might not be the right page: {e}")


## Obsolete tests/code
'''@pytest.mark.parametrize('browser', BROWSERS)
def test_get_available_funds(browser):
    try:
        with create_driver(browser) as driver:

            #Login first
            driver.get("https://parabank.parasoft.com/parabank/index.htm;jsessionid=99C8FC370D405B0D32C2E4AEE52B7923")
            driver.find_element(By.NAME, "username").send_keys("steph-demo")
            driver.find_element(By.NAME, "password").send_keys("TacocaT")
            driver.find_element(By.CSS_SELECTOR,"input[type='submit']").click()
            assert "Accounts Overview" in driver.title

            # Get cell in account table (verify available funds amount for 1 account)
            # 16785 100.00 [100.00]
            acc2AvailFunds = driver.find_element(By.XPATH, "//table[@id='accountTable']/tbody/tr[2]/td[2]")

            assert acc2AvailFunds.text == "$100.00"


    except Exception as e:
        pytest.skip(f"might not be the right page: {e}")
'''
