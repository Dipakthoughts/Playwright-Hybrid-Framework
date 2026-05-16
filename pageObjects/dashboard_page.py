from pageObjects.orders_history_page import OrdersHistoryPage


class DashboardPage:
    """Page Object for the Dashboard Page after login."""

    def __init__(self, page):
        self.page = page

    def go_to_orders(self):
        """Click the ORDERS nav button. Returns OrdersHistoryPage."""
        self.page.get_by_role("button", name="ORDERS").click()
        return OrdersHistoryPage(self.page)
