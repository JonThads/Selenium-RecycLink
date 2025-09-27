#tests/test_center_add_material.py

import pytest_check as check
import utils.config as config
from pages.login_page import LoginPage
from pages.dashboard_page import DashboardPage
from pages.center_materials_page import CenterMaterialsPage

def test_center_add_material(driver):
    login_page = LoginPage(driver)
    dashboard_page = DashboardPage(driver)
    center_materials_page = CenterMaterialsPage(driver)

    # --- Step 1: Open RecycLink ---
    login_page.open()
    assert "RecycLink" in driver.title
    print("RecycLink Page opened successfully")

    # --- Step 2: Login ---
    login_page.click_recycle_now()
    login_page.admin_login()
    check.is_in("admin", driver.current_url.lower())
    check.is_in("Pending", driver.page_source)
    check.is_in("Scheduled", driver.page_source)
    check.is_in("Processing", driver.page_source)
    check.is_in("Recycled", driver.page_source)
    print("Admin Dashboard Page opened successfully")

    # --- Step 3: Navigate to Center Materials Components Tab ---
    dashboard_page.navigate_to_components()
    dashboard_page.navigate_to_center_materials()
    assert "center_materials" in driver.current_url.lower()
    print("Centers Page opened successfully")

    # --- Step 4: Click Add Button for a material ---
    center_materials_page.click_add_button()
    print("Add Material Modal opened successfully")

    # --- Step 5: Add Material for the Center ---
    center_materials_page.confirm_add()
    assert "center_materials.php?success=material_added" in driver.current_url.lower()
    print("Material added successfully")