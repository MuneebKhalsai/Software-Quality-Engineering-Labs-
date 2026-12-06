"""
Lab 02 - Task 02
Exercise 4: Locate a Username Field

Open a login page (GitHub), locate the username field using four different
locator strategies, print a short success message after every lookup, and
close the browser.
"""

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()

try:
    driver.get("https://github.com/login")
    WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.ID, "login_field"))
    )

    # Strategy 1: ID
    username_by_id = driver.find_element(By.ID, "login_field")
    print("Found username field by ID:", username_by_id.get_attribute("name"))

    # Strategy 2: Name
    username_by_name = driver.find_element(By.NAME, "login")
    print("Found username field by NAME:", username_by_name.get_attribute("id"))

    # Strategy 3: CSS Selector
    username_by_css = driver.find_element(By.CSS_SELECTOR, "input#login_field")
    print("Found username field by CSS SELECTOR:", username_by_css.get_attribute("type"))

    # Strategy 4: XPath
    username_by_xpath = driver.find_element(By.XPATH, "//input[@id='login_field']")
    print("Found username field by XPATH:", username_by_xpath.get_attribute("autocomplete"))

finally:
    driver.quit()
