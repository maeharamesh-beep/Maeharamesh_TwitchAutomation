import logging
import time

from selenium.webdriver.common.by import By

from pages.base_page import BasePage

logger = logging.getLogger(__name__)


class StreamerPage(BasePage):
    """
    Represents an individual Twitch channel/streamer page.

    Responsibilities:
    - Handle known modal dialogs that block the view
    - Wait for the page to fully render
    - Capture a screenshot
    """

    # ------------------------------------------------------------------
    # Locators for common modals / overlays
    # ------------------------------------------------------------------

    # "Start watching" / mature-content gate
    _MATURE_ACCEPT = (By.CSS_SELECTOR, "button[data-a-target='player-overlay-mature-accept']")

    # "Watch ad" skip / close button
    _AD_CLOSE = (By.CSS_SELECTOR, "[data-a-target='ad-overlay-skip-button']")

    # Generic close button (×) used in several modal dialogs
    _MODAL_CLOSE = (By.CSS_SELECTOR, "[data-a-target='modal-close-button'], button[aria-label='Close']")

    # Cookie / GDPR consent (can still appear on channel pages)
    _COOKIE_ACCEPT = (By.CSS_SELECTOR, "button[data-a-target='consent-banner-accept']")

    # The video player element — used to confirm the page has loaded
    _VIDEO_PLAYER = (By.CSS_SELECTOR, "video, [data-a-target='video-player']")

    # ------------------------------------------------------------------

    def handle_modals(self) -> None:
        """
        Attempt to dismiss all known modal dialogs.
        Each dismissal is best-effort: we silently skip if the element is absent.
        """
        logger.info("Checking for modals / overlays …")

        # Cookie banner
        self.dismiss_if_present(*self._COOKIE_ACCEPT, timeout=5)

        # Mature content warning — must be accepted before video starts
        if self.dismiss_if_present(*self._MATURE_ACCEPT, timeout=6):
            time.sleep(1)

        # Ad overlay
        self.dismiss_if_present(*self._AD_CLOSE, timeout=6)

        # Generic modal ×
        self.dismiss_if_present(*self._MODAL_CLOSE, timeout=4)

        logger.info("Modal handling complete")

    def wait_for_content(self) -> None:
        """
        Wait until the video player element appears on the page.
        Falls back to a generous time-based wait if the player is not found
        (some channels auto-pause or require interaction).
        """
        logger.info("Waiting for streamer page content to load …")
        self.wait_for_page_load()

        if not self.is_element_present(*self._VIDEO_PLAYER, timeout=15):
            logger.warning(
                "Video player element not detected — waiting an extra 5 s as fallback."
            )
            time.sleep(5)

    def capture_screenshot(self, filepath: str) -> None:
        logger.info("Taking screenshot → %s", filepath)
        self.take_screenshot(filepath)
