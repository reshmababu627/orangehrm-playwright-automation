from playwright.sync_api import Page, expect

class LoginPage:
    def __init__(self, page: Page):
        self.page = page
        self.url = "https://opensource-demo.orangehrmlive.com/"
        self.username_input = page.locator("input[name='username']")
        self.password_input = page.locator("input[name='password']")
        self.login_button = page.locator("button[type='submit']")
        self.alert_message = page.locator(".oxd-alert-content-text")
        self.error_messages = page.locator(".oxd-input-field-error-message")
        self.dashboard_header = page.locator(".oxd-topbar-header-title")

    def navigate(self):
        """Navigates to the OrangeHRM login page."""
        self.page.goto(self.url)

    def login(self, username, password):
        """Performs login action with provided credentials."""
        # Using fill is faster than type and avoids issues with existing text
        if username:
            self.username_input.fill(username)
        else:
            # Explicitly clear if username is empty to trigger validation
            self.username_input.fill("")

        if password:
            self.password_input.fill(password)
        else:
            self.password_input.fill("")
            
        self.login_button.click()

    def get_alert_text(self):
        """Returns the text of the invalid login alert."""
        return self.alert_message.inner_text()

    def get_field_error_text(self, index=0):
        """Returns the text of the field validation error (e.g. 'Required')."""
        # index 0 is usually username, index 1 is password
        return self.error_messages.nth(index).inner_text()

    def is_dashboard_visible(self):
        """Checks if the dashboard header is visible after login."""
        return self.dashboard_header.is_visible()
