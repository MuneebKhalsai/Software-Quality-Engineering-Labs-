"""
Lab 01 - Task 03
Exercise 5: Refresh Verification

Open a website, store the page title before refresh(), call refresh(),
store the page title again, compare both titles, and print whether the
title remained the same.
"""

import time

from selenium import webdriver

driver = webdriver.Chrome()

try:
    driver.get("https://www.wikipedia.org")
    time.sleep(2)

    # Store the title before refreshing the page.
    title_before = driver.title
    print("Title before refresh:", title_before)

    # Refresh the page.
    driver.refresh()
    time.sleep(2)

    # Store the title again after refreshing the page.
    title_after = driver.title
    print("Title after refresh:", title_after)

    # Compare both titles.
    print("Title remained the same:", title_before == title_after)

finally:
    driver.quit()
