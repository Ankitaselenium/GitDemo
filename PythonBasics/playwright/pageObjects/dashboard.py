from .ordersHistory import OrdersHistoryPage


class DashboardPage:
    def __init__(self,page):
#self.page can be accessed anywhere in this class. Anywhere you want to use mention self.page as in step
        self.page = page

    def selectOrdersNavLink(self):
        self.page.get_by_role("button", name="ORDERS").click()
        orderHistoryPage = OrdersHistoryPage(self.page)
        return orderHistoryPage


