"""
Lab 02 - Task 03
Exercise 5: Find Text Inputs with CSS Selector

Open a page that contains a form (W3Schools HTML forms page), find every
input element whose type is "text" using a CSS selector, print the number
of matching elements, and print an identifying attribute for each one.
"""

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()

try:
    driver.get("https://www.w3schools.com/html/html_forms.asp")
    WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.CSS_SELECTOR, "input[type='text']"))
    )

    # Find all text inputs with a CSS attribute selector.
    text_inputs = driver.find_elements(By.CSS_SELECTOR, "input[type='text']")
    print("Number of text inputs found:", len(text_inputs))

    for index, field in enumerate(text_inputs, start=1):
        print(
            f"Input {index}: id={field.get_attribute('id')!r}, "
            f"name={field.get_attribute('name')!r}, "
            f"placeholder={field.get_attribute('placeholder')!r}"
        )

finally:
    driver.quit()
