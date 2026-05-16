import json
import pytest
from playwright.sync_api import Playwright

from pageObjects.login_page import LoginPage
from utils.api_utils import APIUtils

# Load test credentials from JSON
with open("data/credentials.json") as f:
    test_data = json.load(f)
    print(test_data)
    user_credentials_list = test_data["user_credentials"]


@pytest.mark.parametrize("user_credentials", user_credentials_list)
def test_e2e_web_api(playwright: Playwright, browser_instance, user_credentials):
    """
    Hybrid E2E Test: API setup + UI validation.

    Flow:
    1. Create order via API  → get order ID
    2. Login via UI
    3. Navigate to Orders History
    4. Find the API-created order by ID
    5. Verify order success message
    """
    user_email    = user_credentials["userEmail"]
    user_password = user_credentials["userPassword"]

    # Step 1: Create order via API → get order ID
    api_utils = APIUtils()
    order_id = api_utils.create_order(playwright, user_credentials)

    # Step 2: Login via UI
    login_page = LoginPage(browser_instance)
    login_page.navigate()
    dashboard_page = login_page.login(user_email, user_password)

    # Step 3: Navigate to Orders
    order_history_page = dashboard_page.go_to_orders()

    # Step 4: Select the order created via API
    orders_details_page = order_history_page.select_order(order_id)

    # Step 5: Validate success message
    orders_details_page.verify_order_message()
