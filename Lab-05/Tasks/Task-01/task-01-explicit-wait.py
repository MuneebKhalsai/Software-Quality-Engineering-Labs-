"""
Lab 05 - Task 01
Explicit Wait

Open the DemoQA Dynamic Properties page and use explicit waits
(WebDriverWait + Expected Conditions) to interact with the dynamically
enabled elements: enableAfter, colorChange, and visibleAfter.
"""

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()

try:
    driver.get("https://demoqa.com/dynamic-properties")
    wait = WebDriverWait(driver, 15)

    # Wait until the button is visible and enabled, then click it.
    button = wait.until(
        EC.element_to_be_clickable((By.ID, "enableAfter"))
    )
    button.click()
    print("Clicked the 'enableAfter' button after it became clickable.")

    # Wait until the colour-change element is visible.
    color_element = wait.until(
        EC.visibility_of_element_located((By.ID, "colorChange"))
    )
    print("Color change element visible:", color_element.text)

    # Wait until the delayed element becomes visible.
    visible_element = wait.until(
        EC.visibility_of_element_located((By.ID, "visibleAfter"))
    )
    print("Delayed element visible:", visible_element.text)

finally:
    driver.quit()
