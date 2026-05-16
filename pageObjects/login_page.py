from pageObjects.dashboard_page import DashboardPage


class LoginPage:
    """Page Object for the Login Page."""

    def __init__(self, page):
        self.page = page

    def navigate(self):
        """Navigate to the application login URL."""
        self.page.goto("https://rahulshettyacademy.com/client")

    def login(self, user_email, user_password):
        """Fill credentials and click Login. Returns DashboardPage."""
        self.page.get_by_placeholder("email@example.com").fill(user_email)
        self.page.get_by_placeholder("enter your passsword").fill(user_password)
        self.page.get_by_role("button", name="Login").click()
        return DashboardPage(self.page)



    #"userEmail": "rahulshetty@gmail.com",
      #"userPassword": "Iamking@000"
