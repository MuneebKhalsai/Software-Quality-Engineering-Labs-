"""
Lab 01 - Task 04
Exercise 6: Complete Navigation Test

Launch Chrome, maximize the window, open two websites, use back(),
forward(), and refresh(), print the page title at every step, and close
the browser.
"""

import time

from selenium import webdriver

driver = webdriver.Chrome()

try:
    driver.maximize_window()

    # First website.
    driver.get("https://www.wikipedia.org")
    print("First Site Title:", driver.title)
    print("First Site URL:", driver.current_url)
    time.sleep(2)

    # Second website.
    driver.get("https://stackoverflow.com/questions")
    print("Second Site Title:", driver.title)
    print("Second Site URL:", driver.current_url)
    time.sleep(2)

    # Go back to the first website.
    driver.back()
    time.sleep(2)
    print("After Back Current Title:", driver.title)

    # Go forward to the second website.
    driver.forward()
    time.sleep(2)
    print("After Forward Current Title:", driver.title)

    # Refresh the current page.
    driver.refresh()
    time.sleep(2)
    print("After Refresh Current Title:", driver.title)

finally:
    driver.quit()
