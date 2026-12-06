"""
Lab 03 - Task 03
Exercise 5: Radio Button Selection

Locate the gender radio options, select one option, verify its selected
state, select another option, and observe that only one option in the same
group remains selected.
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
    wait.until(EC.presence_of_element_located((By.ID, "gender-radio-1")))

    male = driver.find_element(By.ID, "gender-radio-1")
    female = driver.find_element(By.ID, "gender-radio-2")
    other = driver.find_element(By.ID, "gender-radio-3")

    male_label = driver.find_element(By.CSS_SELECTOR, "label[for='gender-radio-1']")
    female_label = driver.find_element(By.CSS_SELECTOR, "label[for='gender-radio-2']")

    driver.execute_script("arguments[0].scrollIntoView(true);", male_label)
    time.sleep(0.5)

    # Select Male.
    male_label.click()
    print("After selecting Male -> Male:", male.is_selected(),
          "| Female:", female.is_selected(),
          "| Other:", other.is_selected())

    # Select Female. Only Female should remain selected in the group.
    female_label.click()
    print("After selecting Female -> Male:", male.is_selected(),
          "| Female:", female.is_selected(),
          "| Other:", other.is_selected())

    selected_count = sum(
        option.is_selected() for option in (male, female, other)
    )
    print("Number of selected gender options:", selected_count)

finally:
    driver.quit()
