"""
Lab 02 - Task 04
Exercise 6: Locate a Table Cell with XPath

Open a page containing an HTML table (W3Schools HTML tables page), locate
the 2nd <td> element inside the 3rd <tr>, print the cell text, and close
the browser.
"""

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()

try:
    driver.get("https://www.w3schools.com/html/html_tables.asp")
    WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.TAG_NAME, "table"))
    )

    # XPath: the 2nd cell (td[2]) of the 3rd row (tr[3]) in the first table.
    cell = driver.find_element(By.XPATH, "(//table)[1]//tr[3]/td[2]")

    print("Located cell text:", cell.text)

finally:
    driver.quit()
