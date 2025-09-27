# pages/order_form.py

from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class UserOrderForm:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)
        self.order_field = (By.ID, "order_message")

    def fill_order_form(self, order_field):
        wait = WebDriverWait(self.driver, 10)
        subject_element = wait.until(EC.visibility_of_element_located(self.order_field))
        subject_element.clear()
        subject_element.send_keys(order_field)

    def submit_order_form(self):
        submit_button = (By.ID, "submitOrder")
        wait = WebDriverWait(self.driver, 10)
        submit_button_element = wait.until(EC.element_to_be_clickable(submit_button))
        submit_button_element.click()
