#!/usr/bin/env python3
"""
Quick debug script to inspect the Twitch home page structure.
"""

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from utils.driver_factory import DriverFactory
import time

driver = DriverFactory.create_driver(headless=False)

try:
    driver.delete_all_cookies()
    driver.get("https://www.twitch.tv")
    
    # Wait for page to load
    time.sleep(5)
    
    print(f"Page title: {driver.title}")
    print(f"Current URL: {driver.current_url}")
    print(f"Page source length: {len(driver.page_source)}")
    
    # Try to find search-related elements
    print("\n=== Searching for 'search' in page ===")
    
    # Try different selectors
    selectors = [
        ("a[href*='search']", By.CSS_SELECTOR),
        ("button[aria-label*='Search']", By.CSS_SELECTOR),
        ("*[data-test-id*='search']", By.CSS_SELECTOR),
        ("//*[contains(text(), 'Search')]", By.XPATH),
        ("//*[contains(@aria-label, 'search')]", By.XPATH),
    ]
    
    for selector, by in selectors:
        try:
            elements = driver.find_elements(by, selector)
            if elements:
                print(f"\n✓ Found {len(elements)} element(s) with {by} = {selector}")
                for i, el in enumerate(elements[:3]):  # Show first 3
                    print(f"  [{i}] Tag: {el.tag_name}, Text: {el.text[:50]}, href: {el.get_attribute('href')}")
            else:
                print(f"✗ No elements found for {selector}")
        except Exception as e:
            print(f"✗ Error with selector {selector}: {e}")
    
    # Save screenshot
    driver.save_screenshot("screenshots/debug_home.png")
    print("\nScreenshot saved to screenshots/debug_home.png")
    
finally:
    driver.quit()
