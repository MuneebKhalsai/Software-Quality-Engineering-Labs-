"""
Lab 04 - Task 02
Confirm Dialog

Open the DemoQA Alerts page, trigger the confirmation dialog, read its
message, dismiss it with Cancel, and print the result text shown on the
page.
"""

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()

try:
    driver.get("https://demoqa.com/alerts")

    # Trigger the confirmation dialog.
    driver.find_element(By.ID, "confirmButton").click()

    WebDriverWait(driver, 10).until(EC.alert_is_present())
    confirm = driver.switch_to.alert

    print("Confirm text:", confirm.text)
    confirm.dismiss()  # Click Cancel
    print("Confirm dialog dismissed (Cancel).")

    # Read and print the page response after dismissing the dialog.
    result = WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located((By.ID, "confirmResult"))
    )
    print("Page result:", result.text)

finally:
    driver.quit()
