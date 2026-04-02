import pytest
from pages.login_page import LoginPage
from playwright.sync_api import Page, expect

def test_valid_login(page: Page):
    """Test Case 4: Valid username and valid password."""
    login_page = LoginPage(page)
    login_page.navigate()
    
    # Default credentials for OrangeHRM Demo
    login_page.login("Admin", "admin123")
    
    # Assertion: Verify successful login by checking dashboard header
    expect(login_page.dashboard_header).to_be_visible(timeout=10000)
    assert "Dashboard" in login_page.dashboard_header.inner_text()

@pytest.mark.parametrize("username, password, case_name", [
    ("Admin", "wrong_password", "Valid username and invalid password"),      # Case 1
    ("InvalidUser", "admin123", "Invalid username and valid password"),      # Case 2
    ("InvalidUser", "wrong_password", "Invalid username and invalid password")  # Case 3
])
def test_invalid_login_scenarios(page: Page, username, password, case_name):
    """Test Cases 1, 2, 3: Invalid login scenarios."""
    login_page = LoginPage(page)
    login_page.navigate()
    
    login_page.login(username, password)
    
    # Assertion: Verify invalid credentials alert message
    expect(login_page.alert_message).to_be_visible()
    assert login_page.get_alert_text() == "Invalid credentials"

def test_empty_login_validation(page: Page):
    """Test Case 5: Empty login validation."""
    login_page = LoginPage(page)
    login_page.navigate()
    
    # Login with empty fields
    login_page.login("", "")
    
    # Assertion: Verify 'Required' error message below both fields
    # Username error
    expect(login_page.error_messages.nth(0)).to_have_text("Required")
    # Password error
    expect(login_page.error_messages.nth(1)).to_have_text("Required")

