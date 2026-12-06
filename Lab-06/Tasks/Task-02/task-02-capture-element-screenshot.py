"""
Lab 06 - Task 02
Capture an Element Screenshot

Open python.org, locate the page header element, and capture a screenshot
of only that element with element.screenshot().
"""

import time

from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()

try:
    driver.maximize_window()
    driver.get("https://www.python.org")
    time.sleep(2)

    # Locate the header element.
    header = driver.find_element(By.TAG_NAME, "header")

    # Capture only the header.
    header.screenshot("header_screenshot.png")
    print("Header screenshot saved.")

finally:
    driver.quit()
