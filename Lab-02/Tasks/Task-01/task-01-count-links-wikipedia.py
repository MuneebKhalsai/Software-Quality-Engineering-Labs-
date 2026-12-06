"""
Lab 02 - Task 01
Exercise 3: Count Links on Wikipedia

Open the Wikipedia homepage, locate all anchor (<a>) elements using
By.TAG_NAME, print the total number of links, and close the browser.
"""

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()

try:
    driver.get("https://www.wikipedia.org")

    # Wait until the page has loaded at least one anchor element.
    WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.TAG_NAME, "a"))
    )

    # Find every anchor element on the page.
    links = driver.find_elements(By.TAG_NAME, "a")
    print("Total links found on Wikipedia:", len(links))

    # Show a small sample so the result is easy to verify.
    print("\nFirst 5 links:")
    for link in links[:5]:
        print("-", link.text.strip() or "(no visible text)", "->", link.get_attribute("href"))

finally:
    driver.quit()
