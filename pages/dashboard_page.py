# pages/dashboard_page.py

from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class DashboardPage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    # Locators
    # User Dropdown and Logout
    user_dropdown = (By.ID, "userDropdown")
    logout_modal_trigger = (By.ID, "logoutModalTrigger")
    logout_button = (By.ID, "logoutButton")

    # Sidebar
    # Components
    components = (By.ID, "components")
    # Users
    recyclink_centers = (By.ID, "recyclinkCenters")
    user_order_forms = (By.ID, "userOrderForms")
    # Centers
    center_materials = (By.ID, "centerMaterials")
    center_order_forms = (By.ID, "centerOrderForms")

    # Actions
    # Logout
    def open_logout_modal(self):
        self.wait.until(EC.element_to_be_clickable(self.user_dropdown)).click()
        self.wait.until(EC.element_to_be_clickable(self.logout_modal_trigger)).click()

    def confirm_logout(self):
        self.wait.until(EC.element_to_be_clickable(self.logout_button)).click()

    # Navigation
    def navigate_to_components(self):
        self.wait.until(EC.element_to_be_clickable(self.components)).click()

    # Users
    def navigate_to_recyclink_centers(self):
        self.wait.until(EC.element_to_be_clickable(self.recyclink_centers)).click()

        self.wait.until(EC.url_contains("user_centers_main"))

    def navigate_to_order_forms(self):
        self.wait.until(EC.element_to_be_clickable(self.order_forms)).click()

        self.wait.until(EC.url_contains("user_order_list"))

    # Centers
    def navigate_to_center_materials(self):
        self.wait.until(EC.element_to_be_clickable(self.center_materials)).click()

        self.wait.until(EC.url_contains("center_materials"))

    def navigate_to_order_forms(self):
        self.wait.until(EC.element_to_be_clickable(self.order_forms)).click()

        self.wait.until(EC.url_contains("center_forms"))
