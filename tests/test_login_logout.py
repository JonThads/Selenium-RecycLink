#tests/test_login_logout.py

import pytest_check as check
import utils.config as config
from pages.login_page import LoginPage
from pages.dashboard_page import DashboardPage

class TestLoginLogout:
    def test_user_login_logout(self, driver):
        login_page = LoginPage(driver)
        dashboard_page = DashboardPage(driver)

        # --- Step 1: Open RecycLink ---
        login_page.open()
        assert "RecycLink" in driver.title
        print("RecycLink Page opened successfully")

        # --- Step 2: User Login ---
        login_page.click_recycle_now()
        login_page.user_login()
        check.is_in("admin", driver.current_url.lower())
        print("User Dashboard Page opened successfully")

        # --- Step 3: Logout ---
        dashboard_page.open_logout_modal()
        dashboard_page.confirm_logout()
        assert "login" in driver.current_url.lower()
        print("Logout successful | Redirected to Login Page")

    def test_admin_login_logout(self, driver):
        login_page = LoginPage(driver)
        dashboard_page = DashboardPage(driver)

        # --- Step 1: Open RecycLink ---
        login_page.open()
        assert "RecycLink" in driver.title
        print("RecycLink Page opened successfully")

        # --- Step 2: Admin Login ---
        login_page.click_recycle_now()
        login_page.admin_login()
        check.is_in("admin", driver.current_url.lower())
        check.is_in("Pending", driver.page_source)
        check.is_in("Scheduled", driver.page_source)
        check.is_in("Processing", driver.page_source)
        check.is_in("Recycled", driver.page_source)
        print("Admin Dashboard Page opened successfully")

        # --- Step 3: Logout ---
        dashboard_page.open_logout_modal()
        dashboard_page.confirm_logout()
        assert "login" in driver.current_url.lower()
        print("Logout successful | Redirected to Login Page")