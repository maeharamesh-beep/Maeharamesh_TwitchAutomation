import os
import pytest
from utils.driver_factory import DriverFactory


def pytest_addoption(parser):
    parser.addoption(
        "--headless",
        action="store_true",
        default=False,
        help="Run Chrome in headless mode",
    )


@pytest.fixture(scope="session")
def driver(request):
    """Session-scoped WebDriver fixture with mobile emulation enabled."""
    headless = request.config.getoption("--headless")
    os.makedirs("screenshots", exist_ok=True)
    web_driver = DriverFactory.create_driver(headless=headless)
    yield web_driver
    web_driver.quit()
