# pages/recyclink_centers_page.py

from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class RecycLinkCentersPage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    # Locators
    # Action Buttons
    inquire = (By.ID, "inquire")
    recycle = (By.ID, "recycle")

    # Actions
    def click_inquire_button(self):
        self.wait.until(EC.element_to_be_clickable(self.inquire)).click()

        self.wait.until(EC.url_contains("user_inq"))

    def click_recycle_button(self):
        self.wait.until(EC.element_to_be_clickable(self.recycle)).click()

        self.wait.until(EC.url_contains("user_order"))