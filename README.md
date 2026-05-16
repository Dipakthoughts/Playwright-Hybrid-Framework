# 🎭 Playwright Hybrid Automation Framework

> A production-grade test automation framework combining **API Testing** and **UI Automation** using Python, Playwright, and PyTest — following the **Page Object Model (POM)** design pattern.

![Python](https://img.shields.io/badge/Python-3.11-blue?style=flat-square&logo=python)
![Playwright](https://img.shields.io/badge/Playwright-Latest-green?style=flat-square&logo=playwright)
![PyTest](https://img.shields.io/badge/PyTest-Latest-orange?style=flat-square)
![Status](https://img.shields.io/badge/Status-Active-brightgreen?style=flat-square)

---

## 📌 What Makes This Framework Special

Most automation frameworks test UI **or** API separately. This framework **combines both** in a single intelligent flow — using the API to set up test data fast, and the UI to validate the result.

### Core Approach — Hybrid API + UI Testing

```
API: Login → Get Token → Create Order → Get Order ID
                                              ↓
UI:  Navigate → Login → Orders Page → Find Order → Validate Success Message
```

The **smart part**: order creation happens via API (fast, reliable), and only the verification step uses the UI. This makes tests faster and eliminates the fragility of UI-based order creation.

---

## 🛠️ Tech Stack

| Tool | Purpose |
|------|---------|
| Python 3.11 | Primary language |
| Playwright | Browser automation + built-in API requests |
| PyTest | Test runner & framework |
| Page Object Model | Framework design pattern |
| JSON | Data-driven test credentials |
| pytest-html | HTML test reporting |

---

## 📁 Project Structure

```
PlaywrightHybridFramework/
│
├── pageObjects/                    # Page Object Model classes
│   ├── login_page.py               # Login page — navigate, login
│   ├── dashboard_page.py           # Dashboard — navigate to Orders
│   ├── orders_history_page.py      # Orders list — select order by ID
│   └── order_details_page.py       # Order details — verify success message
│
├── tests/                          # All test files
│   └── test_e2e_web_api.py         # ⭐ Main hybrid API + UI test (parametrized)
│
├── utils/
│   └── api_utils.py                # API helper: get_token, create_order
│
├── data/
│   └── credentials.json            # Test user credentials (data-driven)
│
├── reports/                        # Auto-generated (gitignored)
│
├── conftest.py                     # Shared fixtures — browser setup/teardown
├── pytest.ini                      # PyTest configuration & markers
├── requirements.txt                # Project dependencies
└── .gitignore
```

---

## ✨ Key Features

- ✅ **Hybrid API + UI Testing** — API creates order, UI validates it
- ✅ **Page Object Model** — Clean separation of locators and test logic
- ✅ **Data-Driven Testing** — JSON credentials, pytest parametrize
- ✅ **Cross-Browser** — Chrome and Firefox via CLI flag
- ✅ **Token-Based Auth** — Bearer token extracted from login API
- ✅ **HTML Reports** — pytest-html report after every run

---

## 🔑 How the Hybrid Approach Works

```python
# Step 1: Create order via API → get order ID (fast!)
api_utils = APIUtils()
order_id = api_utils.create_order(playwright, user_credentials)

# Step 2: Login via UI
login_page = LoginPage(browser_instance)
login_page.navigate()
dashboard_page = login_page.login(user_email, user_password)

# Step 3: Navigate to Orders → find order → validate
order_history_page = dashboard_page.go_to_orders()
orders_details_page = order_history_page.select_order(order_id)
orders_details_page.verify_order_message()
```

---

## 🚀 How to Run

### 1. Clone the repo
```bash
git clone https://github.com/Dipakthoughts/Playwright-Hybrid-Framework.git
cd PlaywrightHybridFramework
```

### 2. Create virtual environment
```bash
python -m venv venv
venv\Scripts\activate        # Windows
source venv/bin/activate     # Mac/Linux
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
playwright install
```

### 4. Run all tests (Chrome by default)
```bash
pytest
```

### 5. Run on Firefox
```bash
pytest --browser_name firefox
```

### 6. Run specific test
```bash
pytest tests/test_e2e_web_api.py -v -s
```

---

## 🧪 Test Data

Add users to `data/credentials.json` to run the same test with multiple accounts:

```json
{
  "user_credentials": [
    {
      "userEmail": "user@gmail.com",
      "userPassword": "Password@123"
    }
  ]
}
```

---

## 📊 Sample Output

```
========================= test session starts ==========================
collected 1 item

tests/test_e2e_web_api.py::test_e2e_web_api[user_credentials0] PASSED

========================== 1 passed in 28.3s ===========================
```

---

## 👤 Author

**Dipak Chavke** — Junior QA Automation Engineer
- GitHub: [github.com/Dipakthoughts](https://github.com/Dipakthoughts)
- Email: dipchawke6@gmail.com
