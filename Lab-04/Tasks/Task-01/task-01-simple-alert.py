"""
Lab 04 - Task 01
Simple JavaScript Alert

Open the DemoQA Alerts page, trigger the simple alert, read its message,
accept it, and close the browser.
"""

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()

try:
    driver.get("https://demoqa.com/alerts")

    # Trigger the simple JavaScript alert.
    driver.find_element(By.ID, "alertButton").click()

    # Wait until the alert exists, then switch to it.
    WebDriverWait(driver, 10).until(EC.alert_is_present())
    alert = driver.switch_to.alert

    print("Alert text:", alert.text)
    alert.accept()
    print("Alert accepted.")

finally:
    driver.quit()
