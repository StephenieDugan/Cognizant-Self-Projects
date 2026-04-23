import pytest
from selenium.webdriver.common.by import By

from utils.multi_driver_factory import create_driver

@pytest.fixture
def driver():
    with create_driver() as driver:
        yield driver

@pytest.fixture
def register(driver):
    #register a new user
    #fillFields is filled with fake/basic data for security
    fillFields = ("Stephenie","Dugan","234 address ln","Mel","TX","34432","2345676543","234534567","steph-demo","TacocaT")
    driver.get("https://parabank.parasoft.com/parabank/register.htm")
    registerFields = driver.find_elements(By.XPATH, "//table[@class='form2']//input")
    registerFields[0].send_keys(fillFields[0]) # first name
    registerFields[1].send_keys(fillFields[1]) # last name
    registerFields[2].send_keys(fillFields[2]) # address
    registerFields[3].send_keys(fillFields[3]) # city
    registerFields[4].send_keys(fillFields[4]) # state
    registerFields[5].send_keys(fillFields[5]) # zip code
    registerFields[6].send_keys(fillFields[6]) # phone number
    registerFields[7].send_keys(fillFields[7]) # SSN
    registerFields[8].send_keys(fillFields[8]) # username
    registerFields[9].send_keys(fillFields[9]) # password
    registerFields[10].send_keys(fillFields[9]) # re-enter password
    registerFields[11].click()

    #driver.find_element(By.CSS_SELECTOR, "a[@href='logout.htm']").click()
    #assert "Created" in driver.title
    return driver

@pytest.fixture
def login(register):
    try:
        register.get("https://parabank.parasoft.com/parabank/index.htm")
        register.find_element(By.NAME, "username").send_keys("steph-demo")
        register.find_element(By.NAME, "password").send_keys("TacocaT")
        register.find_element(By.CSS_SELECTOR, "input[type='submit']").click()
        #assert "Accounts Overview" in register.title
    except Exception as e:
        pytest.skip(f"might not be registered: {e}")

    return register