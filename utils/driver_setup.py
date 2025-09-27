#utils/driver_setup.py

from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from utils.config import CHROME_DRIVER_PATH

def get_driver():
    options = Options()
    options.add_argument("--ignore-certificate-errors")   # Ignore all SSL certificate errors
    options.add_argument("--allow-insecure-localhost")    # Allow self-signed certs for localhost

    service = Service(CHROME_DRIVER_PATH)
    driver = webdriver.Chrome(service=service, options=options)
    driver.maximize_window()
    
    return driver