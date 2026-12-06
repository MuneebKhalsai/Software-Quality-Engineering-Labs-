"""
Lab 05 - Task 02
Implicit Wait vs Explicit Wait

Measure how long an implicit wait and an explicit wait take to locate
dynamic elements on the DemoQA Dynamic Properties page, then print a short
comparison of the observed behaviour.
"""

import time

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

URL = "https://demoqa.com/dynamic-properties"


def implicit_wait_demo():
    """Locate elements using Selenium's global implicit wait."""
    driver = webdriver.Chrome()
    try:
        driver.implicitly_wait(10)
        driver.get(URL)

        # enableAfter is present immediately but disabled at first.
        start = time.perf_counter()
        button = driver.find_element(By.ID, "enableAfter")
        quick_time = time.perf_counter() - start
        print(
            f"[Implicit] enableAfter returned in {quick_time:.2f}s; "
            f"enabled={button.is_enabled()}"
        )

        # visibleAfter appears in the DOM only after a delay, so the
        # implicit wait polls the DOM until it is found.
        start = time.perf_counter()
        delayed = driver.find_element(By.ID, "visibleAfter")
        delayed_time = time.perf_counter() - start
        print(
            f"[Implicit] visibleAfter located in {delayed_time:.2f}s; "
            f"text={delayed.text!r}"
        )
        return quick_time, delayed_time
    finally:
        driver.quit()


def explicit_wait_demo():
    """Locate the same elements using explicit, condition-based waits."""
    driver = webdriver.Chrome()
    try:
        driver.get(URL)
        wait = WebDriverWait(driver, 10)

        # Wait until the button is actually clickable (visible + enabled).
        start = time.perf_counter()
        button = wait.until(EC.element_to_be_clickable((By.ID, "enableAfter")))
        button_time = time.perf_counter() - start
        button.click()
        print(
            f"[Explicit] enableAfter became clickable in {button_time:.2f}s"
        )

        # Wait until the delayed element is visible.
        start = time.perf_counter()
        delayed = wait.until(
            EC.visibility_of_element_located((By.ID, "visibleAfter"))
        )
        delayed_time = time.perf_counter() - start
        print(
            f"[Explicit] visibleAfter became visible in {delayed_time:.2f}s; "
            f"text={delayed.text!r}"
        )
        return button_time, delayed_time
    finally:
        driver.quit()


print("=== Implicit wait ===")
implicit_quick, implicit_delayed = implicit_wait_demo()

print("\n=== Explicit wait ===")
explicit_button, explicit_delayed = explicit_wait_demo()

print("\n=== Comparison ===")
print(f"enableAfter  : implicit returned in {implicit_quick:.2f}s "
      f"(present but disabled); explicit waited {explicit_button:.2f}s "
      f"until clickable.")
print(f"visibleAfter : implicit {implicit_delayed:.2f}s vs explicit "
      f"{explicit_delayed:.2f}s.")
print("Conclusion: the implicit wait is a global polling setting, while "
      "the explicit wait targets a specific condition and is more precise.")
