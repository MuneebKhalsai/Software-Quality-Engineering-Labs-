"""
Lab 04 - Task 03
Prompt Dialog

Open the DemoQA Alerts page, trigger the prompt dialog, enter a name,
accept the dialog, and verify that the name appears in the response text
displayed on the page.
"""

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()

try:
    driver.get("https://demoqa.com/alerts")

    # DemoQA uses the id "promtButton" (spelling from the site itself).
    driver.find_element(By.ID, "promtButton").click()

    WebDriverWait(driver, 10).until(EC.alert_is_present())
    prompt = driver.switch_to.alert

    print("Prompt message:", prompt.text)
    prompt.send_keys("Muhammad Muneeb")
    prompt.accept()

    # Verify the response displayed on the webpage.
    result = WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located((By.ID, "promptResult"))
    )
    print("Prompt response:", result.text)

finally:
    driver.quit()
