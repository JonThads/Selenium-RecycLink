#tests/test_user_order_form.py

import utils.config as config
from datetime import datetime
from pages.login_page import LoginPage
from pages.dashboard_page import DashboardPage
from pages.recyclink_centers_page import RecycLinkCentersPage
from pages.order_form import UserOrderForm

def test_user_order_form(driver):
    login_page = LoginPage(driver)
    dashboard_page = DashboardPage(driver)
    recyclink_centers_page = RecycLinkCentersPage(driver)
    inquiry_page = UserOrderForm(driver)

    # --- Step 1: Open RecycLink ---
    login_page.open()
    assert "RecycLink" in driver.title
    print("RecycLink Page opened successfully")

    # --- Step 2: Login ---
    login_page.click_recycle_now()
    login_page.user_login()
    assert "admin" in driver.current_url.lower()
    print("Dashboard Page opened successfully")

    # --- Step 3: Navigate to RecycLink Centers Components Tab ---
    dashboard_page.navigate_to_components()
    dashboard_page.navigate_to_recyclink_centers()
    assert "user_centers_main" in driver.current_url.lower()
    print("RecycLink Centers Page opened successfully")

    # --- Step 4: Navigate to RecycLink User Order Form Page ---
    recyclink_centers_page.click_recycle_button()
    assert "user_order" in driver.current_url.lower()
    print("RecycLink User Recycle Page opened successfully")

    # --- Step 5: Fill Up User Order Form ---
    order = f"This is a test order sent at {datetime.now().strftime('%m-%d-%Y %H:%M:%S')}."
    inquiry_page.fill_order_form(order)
    print("User Order Form filled up successfully")

    # --- Step 6: Submit User Inquiry Form ---
    inquiry_page.submit_order_form()
    assert "user_centers_main.php?success=order_success" in driver.current_url.lower()
    print("User Order Form submitted successfully")