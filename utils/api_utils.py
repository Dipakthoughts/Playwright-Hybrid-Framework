from playwright.sync_api import Playwright

# Same payload as original - product ID unchanged
ORDERS_PAYLOAD = {
    "orders": [
        {"country": "India", "productOrderedId": "6960eae1c941646b7a8b3ed3"}
    ]
}


class APIUtils:
    """
    Utility class for all API interactions.
    Gets auth token and creates orders via API
    before UI tests run — faster and more stable than UI order creation.
    """

    def get_token(self, playwright: Playwright, user_credentials: dict) -> str:
        """
        Calls the login API and returns the Bearer token.
        Same logic as original getToken() method.
        """
        user_email    = user_credentials["userEmail"]
        user_password = user_credentials["userPassword"]

        api_request_context = playwright.request.new_context(
            base_url="https://rahulshettyacademy.com"
        )
        response = api_request_context.post(
            url="/api/ecom/auth/login",
            data={"userEmail": user_email, "userPassword": user_password}
        )
        assert response.ok
        print(response.json())
        return response.json()["token"]

    def create_order(self, playwright: Playwright, user_credentials: dict) -> str:
        """
        Creates an order via API and returns the order ID.
        Same logic as original createOrder() method.
        """
        token = self.get_token(playwright, user_credentials)

        api_request_context = playwright.request.new_context(
            base_url="https://rahulshettyacademy.com"
        )
        response = api_request_context.post(
            "/api/ecom/order/create-order",
            data=ORDERS_PAYLOAD,
            headers={
                "Authorization": token,
                "Content-Type": "application/json"
            }
        )
        print(response.json())
        order_id = response.json()["orders"][0]
        return order_id
