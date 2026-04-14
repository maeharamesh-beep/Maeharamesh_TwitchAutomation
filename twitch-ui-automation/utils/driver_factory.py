from selenium import webdriver
from selenium.webdriver.chrome.options import Options


class DriverFactory:
    """
    Factory that creates a Chrome WebDriver instance configured for
    mobile emulation (390×844, Pixel-ratio 3, touch enabled).

    This is the single place to change browser/device settings,
    keeping the rest of the framework device-agnostic.
    """

    _MOBILE_EMULATION = {
        "deviceMetrics": {
            "width": 390,
            "height": 844,
            "pixelRatio": 3.0,
            "touch": True,
        },
        "userAgent": (
            "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
            "AppleWebKit/537.36 (KHTML, like Gecko) "
            "Chrome/124.0.0.0 Safari/537.36"
        ),
    }

    @classmethod
    def create_driver(cls, headless: bool = False) -> webdriver.Chrome:
        options = Options()
        options.add_experimental_option("mobileEmulation", cls._MOBILE_EMULATION)

        # Stability flags
        options.add_argument("--no-sandbox")
        options.add_argument("--disable-dev-shm-usage")
        options.add_argument("--disable-gpu")
        options.add_argument("--disable-infobars")
        options.add_argument("--disable-extensions")
        options.add_argument("--disable-notifications")
        options.add_argument("--ignore-certificate-errors")
        options.add_argument("--ignore-ssl-errors=yes")
        options.add_argument("--allow-running-insecure-content")
        options.add_argument("--no-proxy-server")
        # Suppress "Chrome is being controlled by automated test software" bar
        options.add_experimental_option("excludeSwitches", ["enable-automation"])
        options.add_experimental_option("useAutomationExtension", False)

        if headless:
            options.add_argument("--headless=new")
            options.add_argument("--window-size=390,844")

        # Selenium 4.6+ includes Selenium Manager which auto-downloads the
        # correct chromedriver for the current platform — no webdriver-manager needed.
        driver = webdriver.Chrome(options=options)
        driver.implicitly_wait(10)
        return driver
