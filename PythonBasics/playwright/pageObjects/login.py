from .dashboard import DashboardPage

class LoginPage:
    def __init__(self,page):
#self.page can be accessed anywhere in this class. Anywhere you want to use mention self.page as in step
        self.page = page

    def navigate(self):
        self.page.goto("https://rahulshettyacademy.com/client")

    def login(self,userEmail, userPassword):
        self.page.get_by_placeholder("email@example.com").fill(userEmail)
        self.page.get_by_placeholder("enter your passsword").fill(userPassword)
        self.page.get_by_role("button", name="Login").click()
        # Create object for dashboard.py page so that it will click on Orders button post login
        dashboardPage = DashboardPage(self.page)
        return dashboardPage