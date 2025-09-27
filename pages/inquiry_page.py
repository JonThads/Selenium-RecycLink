# pages/inquiry_page.py

from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class InquiryPage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)
        self.subject_field = (By.ID, "subject")
        self.inquiry_field = (By.ID, "inquiry")

    def fill_inquiry(self, subject, inquiry_text):
        wait = WebDriverWait(self.driver, 10)
        subject_element = wait.until(EC.visibility_of_element_located(self.subject_field))
        subject_element.clear()
        subject_element.send_keys(subject)

        inquiry_element = wait.until(EC.visibility_of_element_located(self.inquiry_field))
        inquiry_element.clear()
        inquiry_element.send_keys(inquiry_text)

    def submit_inquiry(self):
        submit_button = (By.ID, "submitInquiry")
        wait = WebDriverWait(self.driver, 10)
        submit_button_element = wait.until(EC.element_to_be_clickable(submit_button))
        submit_button_element.click()
