"""
Lab 06 - Task 01
Capture Full-Page Screenshots

Open three websites, save a full-page screenshot of each one with
driver.save_screenshot(), and close the browser.
"""

import time

from selenium import webdriver

WEBSITES = [
    ("Wikipedia", "https://www.wikipedia.org", "wikipedia_screenshot.png"),
    ("Python", "https://www.python.org", "python_screenshot.png"),
    ("GitHub", "https://www.github.com", "github_screenshot.png"),
]

driver = webdriver.Chrome()

try:
    driver.maximize_window()

    for number, (name, url, filename) in enumerate(WEBSITES, start=1):
        driver.get(url)
        time.sleep(2)

        # Save a screenshot of the current browser page.
        driver.save_screenshot(filename)
        print(f"Screenshot {number} saved.")

finally:
    driver.quit()
