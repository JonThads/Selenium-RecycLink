#tests/test_user_inquiry.py

import utils.config as config
from datetime import datetime
from pages.login_page import LoginPage
from pages.dashboard_page import DashboardPage
from pages.recyclink_centers_page import RecycLinkCentersPage
from pages.inquiry_page import InquiryPage

def test_user_inquiry(driver):
    login_page = LoginPage(driver)
    dashboard_page = DashboardPage(driver)
    recyclink_centers_page = RecycLinkCentersPage(driver)
    inquiry_page = InquiryPage(driver)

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

    # --- Step 4: Navigate to RecycLink User Inquiry Page ---
    recyclink_centers_page.click_inquire_button()
    assert "user_inq" in driver.current_url.lower()
    print("RecycLink User Inquiry Page opened successfully")

    # --- Step 5: Fill Up User Inquiry Form ---
    subject = "Test Subject"
    message = f"This is a test inquiry message sent at {datetime.now().strftime('%m-%d-%Y %H:%M:%S')}."
    inquiry_page.fill_inquiry(subject, message)
    print("User Inquiry Form filled up successfully")

    # --- Step 6: Submit User Inquiry Form ---
    inquiry_page.submit_inquiry()
    assert "user_centers_main.php?success=inquiry_submitted" in driver.current_url.lower()
    print("User Inquiry submitted successfully")