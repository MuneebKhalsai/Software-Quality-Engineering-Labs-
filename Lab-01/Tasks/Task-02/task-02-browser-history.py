"""
Lab 01 - Task 02
Exercise 4: Browser History

Open three different web pages in sequence, use back() twice, print the
current page title after the Back operations, use forward() once, print the
title again, and close the browser.
"""

import time

from selenium import webdriver

PAGES = [
    "https://www.wikipedia.org",
    "https://stackoverflow.com/questions",
    "https://www.python.org",
]

driver = webdriver.Chrome()

try:
    # Open three pages in sequence.
    for url in PAGES:
        driver.get(url)
        print("Opened:", driver.title)
        time.sleep(2)

    # Move back twice.
    driver.back()
    time.sleep(2)
    driver.back()
    time.sleep(2)
    print("After two Back operations:", driver.title)

    # Move forward once.
    driver.forward()
    time.sleep(2)
    print("After one Forward operation:", driver.title)

finally:
    driver.quit()
