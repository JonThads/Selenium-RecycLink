# pages/center_materials_page.py

from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class CenterMaterialsPage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    # Locators
    # Action Buttons
    add = (By.ID, "addMaterial")
    add_material_modal = (By.ID, "addMaterialModal")
    add_modal_button = (By.ID, "addToCenter")
    remove = (By.ID, "removeMaterial")
    remove_material_modal = (By.ID, "removeMaterialModal")
    remove_modal_button = (By.ID, "removeFromCenter")

    # Actions
    def click_add_button(self):
        self.wait.until(EC.element_to_be_clickable(self.add)).click()

    def confirm_add(self):
        self.wait.until(EC.element_to_be_clickable(self.add_modal_button)).click()
        self.wait.until(EC.url_contains("center_materials.php?success=material_added"))

    def click_remove_button(self):
        self.wait.until(EC.element_to_be_clickable(self.remove)).click()

    def confirm_remove(self):
        self.wait.until(EC.element_to_be_clickable(self.remove_modal_button)).click()
        self.wait.until(EC.url_contains("center_materials.php?success=material_removed"))