import logging
import time

from selenium.common.exceptions import TimeoutException, NoSuchElementException
from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

logger = logging.getLogger(__name__)


class BasePage:
    """
    Base class for all Page Objects.

    Provides reusable wrappers for Selenium actions (click, type, scroll, wait)
    so individual pages stay concise and DRY.
    """

    DEFAULT_TIMEOUT = 15  # seconds

    def __init__(self, driver: WebDriver) -> None:
        self.driver = driver
        self.wait = WebDriverWait(driver, self.DEFAULT_TIMEOUT)

    # ------------------------------------------------------------------
    # Element finders
    # ------------------------------------------------------------------

    def find(self, by: str, locator: str):
        """Wait until element is present in DOM and return it."""
        return self.wait.until(
            EC.presence_of_element_located((by, locator)),
            message=f"Element not found: {locator}",
        )

    def find_visible(self, by: str, locator: str):
        """Wait until element is visible and return it."""
        return self.wait.until(
            EC.visibility_of_element_located((by, locator)),
            message=f"Element not visible: {locator}",
        )

    def find_all(self, by: str, locator: str):
        """Wait until at least one element is present and return the list."""
        self.wait.until(EC.presence_of_element_located((by, locator)))
        return self.driver.find_elements(by, locator)

    def find_clickable(self, by: str, locator: str):
        return self.wait.until(
            EC.element_to_be_clickable((by, locator)),
            message=f"Element not clickable: {locator}",
        )

    # ------------------------------------------------------------------
    # Actions
    # ------------------------------------------------------------------

    def click(self, by: str, locator: str) -> None:
        element = self.find_clickable(by, locator)
        self.driver.execute_script("arguments[0].scrollIntoView({block:'center'});", element)
        element.click()
        logger.debug("Clicked: %s", locator)

    def js_click(self, by: str, locator: str) -> None:
        """JavaScript click — useful when normal click is intercepted."""
        element = self.find(by, locator)
        self.driver.execute_script("arguments[0].click();", element)
        logger.debug("JS-clicked: %s", locator)

    def type_text(self, by: str, locator: str, text: str) -> None:
        element = self.find_clickable(by, locator)
        element.clear()
        element.send_keys(text)
        logger.debug("Typed '%s' into: %s", text, locator)

    def scroll_down(self, pixels: int = 600) -> None:
        self.driver.execute_script(f"window.scrollBy(0, {pixels});")
        time.sleep(0.8)  # brief pause for content to render after scroll
        logger.debug("Scrolled down %dpx", pixels)

    def take_screenshot(self, filepath: str) -> None:
        self.driver.save_screenshot(filepath)
        logger.info("Screenshot saved → %s", filepath)

    # ------------------------------------------------------------------
    # Helpers
    # ------------------------------------------------------------------

    def is_element_present(self, by: str, locator: str, timeout: int = 5) -> bool:
        """Return True if element appears within *timeout* seconds."""
        try:
            WebDriverWait(self.driver, timeout).until(
                EC.presence_of_element_located((by, locator))
            )
            return True
        except TimeoutException:
            return False

    def dismiss_if_present(self, by: str, locator: str, timeout: int = 5) -> bool:
        """Click element if it exists; silently skip if not. Returns True if dismissed."""
        if self.is_element_present(by, locator, timeout):
            try:
                self.driver.find_element(by, locator).click()
                logger.info("Dismissed overlay: %s", locator)
                return True
            except NoSuchElementException:
                pass
        return False

    def wait_for_url_contains(self, partial_url: str, timeout: int = 15) -> None:
        WebDriverWait(self.driver, timeout).until(
            EC.url_contains(partial_url),
            message=f"URL did not contain '{partial_url}' within {timeout}s",
        )

    def wait_for_page_load(self, timeout: int = 20) -> None:
        """Wait until document.readyState == 'complete'."""
        WebDriverWait(self.driver, timeout).until(
            lambda d: d.execute_script("return document.readyState") == "complete"
        )
