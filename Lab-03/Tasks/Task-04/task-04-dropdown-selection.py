"""
Lab 03 - Task 04
Exercise 6: Dropdown Selection

Locate a standard HTML select dropdown (DemoQA Select Menu page), select
options by visible text, index, and value, and print the selected option
after each action.
"""

import time

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select, WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()

try:
    driver.maximize_window()
    driver.get("https://demoqa.com/select-menu")

    wait = WebDriverWait(driver, 15)
    wait.until(EC.presence_of_element_located((By.ID, "oldSelectMenu")))

    dropdown_element = driver.find_element(By.ID, "oldSelectMenu")
    driver.execute_script("arguments[0].scrollIntoView(true);", dropdown_element)
    time.sleep(0.5)

    dropdown = Select(dropdown_element)

    # Select by visible text.
    dropdown.select_by_visible_text("Purple")
    print("Selected by visible text 'Purple':",
          dropdown.first_selected_option.text)

    # Select by index.
    dropdown.select_by_index(3)
    print("Selected by index 3:",
          dropdown.first_selected_option.text)

    # Select by value.
    dropdown.select_by_value("6")
    print("Selected by value '6':",
          dropdown.first_selected_option.text)

finally:
    driver.quit()
