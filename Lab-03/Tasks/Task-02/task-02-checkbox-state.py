"""
Lab 03 - Task 02
Exercise 4: Checkbox State Verification

Locate a checkbox, record its initial state with is_selected(), click it,
verify the new state, click it again, and verify that it returns to its
original state.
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
    wait.until(EC.presence_of_element_located((By.ID, "hobbies-checkbox-1")))

    # The real checkbox input is visually hidden, so its label is clicked.
    checkbox = driver.find_element(By.ID, "hobbies-checkbox-1")
    label = driver.find_element(By.CSS_SELECTOR, "label[for='hobbies-checkbox-1']")

    initial_state = checkbox.is_selected()
    print("Initial checkbox state:", initial_state)

    driver.execute_script("arguments[0].scrollIntoView(true);", label)
    time.sleep(0.5)

    # First click: the state should change.
    label.click()
    after_first_click = checkbox.is_selected()
    print("After first click:", after_first_click)

    # Second click: the state should return to the initial state.
    label.click()
    after_second_click = checkbox.is_selected()
    print("After second click:", after_second_click)

    print("Returned to original state:", after_second_click == initial_state)

finally:
    driver.quit()
