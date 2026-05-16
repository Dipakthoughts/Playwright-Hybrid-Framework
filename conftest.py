import pytest


def pytest_addoption(parser):
    parser.addoption(
        "--browser_name",
        action="store",
        default="chrome",
        help="Browser to run tests on: chrome | firefox"
    )


@pytest.fixture
def browser_instance(playwright, request):
    """
    Fixture: Launches the selected browser before each test,
    yields a fresh page, and closes everything after the test.
    """
    browser_name = request.config.getoption("--browser_name")

    if browser_name == "chrome":
        browser = playwright.chromium.launch(headless=False)
    elif browser_name == "firefox":
        browser = playwright.firefox.launch(headless=False)

    context = browser.new_context()
    page = context.new_page()

    yield page

    context.close()
    browser.close()
