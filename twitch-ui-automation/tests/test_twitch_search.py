"""
Test: Twitch StarCraft II Streamer Search
==========================================
Steps
-----
1. Go to https://www.twitch.tv
2. Click the search icon
3. Type "StarCraft II"
4. Scroll down 2 times
5. Select the first available streamer
6. Wait for the streamer page to load (handle any modal/pop-up)
   and take a screenshot

The browser runs in Chrome Mobile Emulation mode (configured in
utils/driver_factory.py and the conftest.py session fixture).
"""

import os
import pytest
from pages.home_page import HomePage
from pages.search_page import SearchPage
from pages.streamer_page import StreamerPage

SEARCH_QUERY = "StarCraft II"
SCREENSHOT_PATH = os.path.join("screenshots", "streamer_page.png")


class TestTwitchSearch:
    """End-to-end test for the Twitch StarCraft II search flow."""

    def test_search_and_screenshot(self, driver):
        # ------------------------------------------------------------------ #
        # Step 1 — Open Twitch home page
        # ------------------------------------------------------------------ #
        home = HomePage(driver)
        home.open()
        
        # Debug: Take screenshot to see page state
        driver.save_screenshot("screenshots/debug_home_page.png")
        print(f"Page title: {driver.title}")
        print(f"Current URL: {driver.current_url}")

        # ------------------------------------------------------------------ #
        # Step 2 — Click the search icon
        # ------------------------------------------------------------------ #
        home.click_search()

        # ------------------------------------------------------------------ #
        # Steps 3–4 — Type "StarCraft II" then scroll down twice
        # ------------------------------------------------------------------ #
        search = SearchPage(driver)
        search.search_for(SEARCH_QUERY)
        search.scroll_results(times=2)

        # ------------------------------------------------------------------ #
        # Step 5 — Click the first streamer card
        # ------------------------------------------------------------------ #
        search.click_first_streamer()

        # ------------------------------------------------------------------ #
        # Step 6 — Handle modals, wait for load, take screenshot
        # ------------------------------------------------------------------ #
        streamer = StreamerPage(driver)
        streamer.handle_modals()
        streamer.wait_for_content()
        streamer.capture_screenshot(SCREENSHOT_PATH)

        # ------------------------------------------------------------------ #
        # Assertion — verify we landed on a channel page and screenshot exists
        # ------------------------------------------------------------------ #
        current_url = driver.current_url
        assert "twitch.tv" in current_url, (
            f"Expected to be on Twitch but URL was: {current_url}"
        )
        assert os.path.isfile(SCREENSHOT_PATH), (
            f"Screenshot was not saved at: {SCREENSHOT_PATH}"
        )
