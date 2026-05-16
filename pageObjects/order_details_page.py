from playwright.sync_api import expect


class OrderDetailsPage:
    """Page Object for the Order Details / Confirmation Page."""

    def __init__(self, page):
        self.page = page

    def verify_order_message(self):
        """Assert the order success message is displayed."""
        expect(self.page.locator(".tagline")).to_have_text(
            "Thank you for Shopping With Us"
        )
