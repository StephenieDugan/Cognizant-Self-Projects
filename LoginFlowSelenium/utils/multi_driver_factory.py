from contextlib import contextmanager
from selenium import webdriver
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.firefox.options import Options as FirefoxOptions
from selenium.webdriver.edge.options import Options as EdgeOptions
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.firefox.service import Service as FirefoxService
from selenium.webdriver.edge.service import Service as EdgeService
from webdriver_manager.chrome import ChromeDriverManager
from webdriver_manager.firefox import GeckoDriverManager
from webdriver_manager.microsoft import EdgeChromiumDriverManager


@contextmanager
def create_driver(browser: str = "chrome", headless: bool = False):
   driver = None

   try:
       if browser.lower() == "chrome":
           options = ChromeOptions()
           if headless:
               options.add_argument("--headless")

           service = ChromeService(ChromeDriverManager().install())
           driver = webdriver.Chrome(service=service, options=options)


       elif browser.lower() == "firefox":
           options = FirefoxOptions()
           if headless:
               options.add_argument("-headless")

           service = FirefoxService(GeckoDriverManager().install())
           driver = webdriver.Firefox(service=service, options=options)

       elif browser.lower() == "edge":
           options = EdgeOptions()
           if headless:
               options.add_argument("--headless")

           service = EdgeService(EdgeChromiumDriverManager().install())
           driver = webdriver.Edge(service=service, options=options)

       else:
           raise ValueError(f"Unsupported browser type {browser}")

       driver.implicitly_wait(20)
       yield driver

   finally:
       if driver:
           driver.quit()


def get_browser_version(browser: str):
    with create_driver(browser=browser) as driver:
        return driver.capabilities['browserVersion']