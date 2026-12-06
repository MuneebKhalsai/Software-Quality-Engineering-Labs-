"""
Lab 07 - Task 03
Password Mismatch Validation

Open the registration page, enter two different passwords, submit the form,
read the error message displayed by the application, and save a screenshot
of the result.
"""

import time

from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()

try:
    driver.maximize_window()
    driver.get("https://practice.expandtesting.com/register")

    driver.find_element(By.ID, "username").send_keys("testuser12345")
    driver.find_element(By.ID, "password").send_keys("Password@123")
    driver.find_element(By.ID, "confirmPassword").send_keys("Different@456")

    submit_btn = driver.find_element(By.XPATH, "//button[@type='submit']")
    driver.execute_script("arguments[0].scrollIntoView(true);", submit_btn)
    driver.execute_script("arguments[0].click();", submit_btn)
    time.sleep(2)

    # Read the error message shown by the application.
    error = driver.find_element(By.ID, "flash").text
    print("Error message:", error)

    driver.save_screenshot("task-03-password-mismatch.png")

finally:
    driver.quit()
