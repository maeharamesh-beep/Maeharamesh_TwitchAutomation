#!/usr/bin/env python3
"""
Debug script to check search button visibility and clickability.
"""

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from utils.driver_factory import DriverFactory
import time

driver = DriverFactory.create_driver(headless=False)

try:
    driver.delete_all_cookies()
    driver.get("https://www.twitch.tv")
    
    print(f"Page loaded. URL: {driver.current_url}")
    print(f"Page title: {driver.title}")
    
    time.sleep(3)
    
    # Find search buttons
    search_buttons = driver.find_elements(By.CSS_SELECTOR, "button[aria-label*='Search']")
    print(f"\nFound {len(search_buttons)} search button(s)")
    
    if search_buttons:
        for i, btn in enumerate(search_buttons):
            print(f"\nButton {i}:")
            print(f"  Displayed: {btn.is_displayed()}")
            print(f"  Enabled: {btn.is_enabled()}")
            print(f"  Tag name: {btn.tag_name}")
            print(f"  aria-label: {btn.get_attribute('aria-label')}")
            print(f"  Size: {btn.size}")
            print(f"  Location: {btn.location}")
    
    # Try to wait for it to be clickable
    print("\nWaiting for first button to be clickable (5 sec timeout)...")
    try:
        wait = WebDriverWait(driver, 5)
        element = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "button[aria-label*='Search']")))
        print("✓ Button is clickable!")
        element.click()
        print("✓ Clicked successfully!")
    except Exception as e:
        print(f"✗ Failed: {e}")
    
    driver.save_screenshot("screenshots/debug_search_btn.png")
    print("\nScreenshot saved to screenshots/debug_search_btn.png")
    
finally:
    driver.quit()
