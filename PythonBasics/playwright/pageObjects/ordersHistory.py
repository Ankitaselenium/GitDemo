from .orderDetails import OrderDetailsPage


class OrdersHistoryPage:

    def __init__(self,page):
        self.page = page

    def selectOrder(self,orderId):
        # check whether same order id is added in the cart or not
        row = self.page.locator("tr").filter(has_text=orderId)
        # row.get_by_role....... scans row wise and then click on exact order details via clicking on View button
        row.get_by_role("button", name="View").click()
        orderDetailsPage = OrderDetailsPage(self.page)
        return orderDetailsPage
