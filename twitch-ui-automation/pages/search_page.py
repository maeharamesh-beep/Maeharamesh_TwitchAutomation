import logging
import time

from selenium.webdriver.common.by import By

from pages.base_page import BasePage

logger = logging.getLogger(__name__)


class SearchPage(BasePage):
    """
    Represents the Twitch search results page.

    Responsibilities:
    - Enter a search query
    - Scroll through results
    - Return the URL of the first live channel found
    """

    # Locators ---------------------------------------------------------------

    # The search input that appears after clicking the search icon
    _SEARCH_INPUT = (By.CSS_SELECTOR, "input[type='search'], input[data-a-target='tw-input']")

    # Streamer/channel cards - try multiple selectors for different page layouts
    _STREAM_CARD = (
        By.CSS_SELECTOR,
        "[data-target='search-result'], a[href^='/'], article, div[data-test-selector*='channel']",
    )
    
    # Alternative: any clickable link that looks like a channel
    _CHANNEL_LINK = (
        By.XPATH,
        "//a[contains(@href, '/') and not(contains(@href, '#')) and not(contains(@href, 'http'))]",
    )

    # -----------------------------------------------------------------------

    def search_for(self, query: str) -> None:
        logger.info("Searching for: %s", query)
        search_input = self.find_clickable(*self._SEARCH_INPUT)
        search_input.clear()
        search_input.send_keys(query)
        # Press Enter to submit the search
        search_input.send_keys("\n")
        # Wait for results page to load
        self.wait_for_url_contains("/search")
        # Allow results to render
        time.sleep(2)

    def scroll_results(self, times: int = 2, pixels: int = 600) -> None:
        """Scroll down *times* times to load more results."""
        for i in range(times):
            logger.info("Scrolling down (%d/%d)", i + 1, times)
            self.scroll_down(pixels)

    def click_first_streamer(self) -> str:
        """
        Click the first available streamer card and return the streamer
        channel URL so the caller can assert it later.
        """
        logger.info("Looking for a streamer card to click")

        # Try the primary selector first; fall back to simpler ones
        for locator in (self._STREAM_CARD, self._CHANNEL_LINK):
            cards = self.driver.find_elements(*locator)
            if cards:
                first = cards[0]
                # Grab href before clicking (it may not be available afterwards)
                href = first.get_attribute("href") or ""
                logger.info("Clicking streamer card → %s", href)
                self.driver.execute_script(
                    "arguments[0].scrollIntoView({block:'center'});", first
                )
                first.click()
                return href

        raise RuntimeError("No streamer cards found on the search results page.")
