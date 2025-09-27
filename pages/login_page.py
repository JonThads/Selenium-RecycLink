# pages/login_page.py

from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import utils.config as config

class LoginPage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    # Locators
    recycle_now_btn = (By.ID, "recycleNow")
    username_field = (By.ID, "username")
    password_field = (By.ID, "password")
    login_btn = (By.ID, "login")

    # Actions
    def open(self):
        self.driver.get(config.BASE_URL)

    def click_recycle_now(self):
        self.wait.until(EC.element_to_be_clickable(self.recycle_now_btn)).click()

    def user_login(self):
        self.wait.until(EC.visibility_of_element_located(self.username_field)).send_keys(config.USER_USERNAME)
        self.wait.until(EC.visibility_of_element_located(self.password_field)).send_keys(config.USER_PASSWORD)
        self.wait.until(EC.element_to_be_clickable(self.login_btn)).click()

        self.wait.until(EC.url_contains("admin"))

    def admin_login(self):
        self.wait.until(EC.visibility_of_element_located(self.username_field)).send_keys(config.ADMIN_USERNAME)
        self.wait.until(EC.visibility_of_element_located(self.password_field)).send_keys(config.ADMIN_PASSWORD)
        self.wait.until(EC.element_to_be_clickable(self.login_btn)).click()

        self.wait.until(EC.url_contains("admin"))