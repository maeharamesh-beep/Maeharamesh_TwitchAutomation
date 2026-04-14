import logging

from selenium.webdriver.common.by import By

from pages.base_page import BasePage

logger = logging.getLogger(__name__)

URL = "https://www.twitch.tv"


class HomePage(BasePage):
    """
    Represents the Twitch home / landing page.

    Responsibilities:
    - Navigate to Twitch
    - Dismiss any cookie / consent banners
    - Click the search icon to reach the search experience
    """

    # Locators ---------------------------------------------------------------

    # The search input field
    _SEARCH_INPUT = (By.CSS_SELECTOR, "input[placeholder*='Search']")

    # Cookie / GDPR consent button (EU users)
    _COOKIE_ACCEPT = (By.CSS_SELECTOR, "button[data-a-target='consent-banner-accept']")

    # -----------------------------------------------------------------------

    def open(self) -> "HomePage":
        logger.info("Opening Twitch home page")
        # Clear cookies to avoid auto-redirects to previously visited pages
        self.driver.delete_all_cookies()
        self.driver.get(URL)
        # Wait with a shorter timeout to avoid hangs
        self.wait_for_page_load(timeout=10)
        self._dismiss_cookie_banner()
        return self

    def _dismiss_cookie_banner(self) -> None:
        self.dismiss_if_present(*self._COOKIE_ACCEPT, timeout=6)

    def click_search(self) -> None:
        logger.info("Clicking search input")
        self.click(*self._SEARCH_INPUT)
