from pageObjects.order_details_page import OrderDetailsPage


class OrdersHistoryPage:
    """Page Object for the Orders History / List Page."""

    def __init__(self, page):
        self.page = page

    def select_order(self, order_id):
        """Find the row matching order_id and click View. Returns OrderDetailsPage."""
        row = self.page.locator("tr").filter(has_text=order_id)
        row.get_by_role("button", name="View").click()
        return OrderDetailsPage(self.page)
