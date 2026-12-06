"""
Lab 03 - Task 01
Exercise 3: Registration Form Basics

Open the DemoQA practice form, fill first name, last name, email, and
mobile number, select a gender option, verify the entered values, and
close the browser.
"""

import time

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()

try:
    driver.maximize_window()
    driver.get("https://demoqa.com/automation-practice-form")

    wait = WebDriverWait(driver, 15)
    wait.until(EC.presence_of_element_located((By.ID, "firstName")))

    # Locate the text fields.
    first_name = driver.find_element(By.ID, "firstName")
    last_name = driver.find_element(By.ID, "lastName")
    email = driver.find_element(By.ID, "userEmail")
    mobile = driver.find_element(By.ID, "userNumber")

    # Fill the form.
    first_name.send_keys("Muhammad")
    last_name.send_keys("Muneeb")
    email.send_keys("muneeb@example.com")
    mobile.send_keys("03012345465")

    # Select the Male gender option using its label.
    gender_label = driver.find_element(
        By.CSS_SELECTOR, "label[for='gender-radio-1']"
    )
    driver.execute_script("arguments[0].scrollIntoView(true);", gender_label)
    time.sleep(0.5)
    gender_label.click()

    # Verify the entered values.
    print("First name:", first_name.get_attribute("value"))
    print("Last name:", last_name.get_attribute("value"))
    print("Email:", email.get_attribute("value"))
    print("Mobile:", mobile.get_attribute("value"))

    gender_input = driver.find_element(By.ID, "gender-radio-1")
    print("Gender (Male) selected:", gender_input.is_selected())

finally:
    driver.quit()
