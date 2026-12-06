"""
Lab 01 - Task 01
Exercise 3: Three Website Navigation

Launch Chrome, open three different websites, print the title and current URL
of each website, go back twice, go forward once, and close the browser.
"""

import time

from selenium import webdriver

# Websites used in this task.
WEBSITES = [
    ("GitHub", "https://github.com"),
    ("Google", "https://www.google.com"),
    ("Kidzify Toys", "https://kidzifytoys.com"),
]

driver = webdriver.Chrome()

try:
    # Open the three websites and print their title and current URL.
    for name, url in WEBSITES:
        driver.get(url)
        print(f"{name} Title: {driver.title}")
        print(f"{name} URL: {driver.current_url}")
        time.sleep(2)

    # Go back twice.
    driver.back()
    print("After first Back:", driver.title)
    time.sleep(2)

    driver.back()
    print("After second Back:", driver.title)
    time.sleep(2)

    # Go forward once.
    driver.forward()
    print("After Forward:", driver.title)
    time.sleep(2)

finally:
    # Always close the browser session.
    driver.quit()
