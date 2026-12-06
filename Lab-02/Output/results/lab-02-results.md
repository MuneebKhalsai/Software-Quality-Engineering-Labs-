# Lab 02 – Result Report

## Environment

- Python 3
- Selenium WebDriver
- Google Chrome
- Windows

## Task Results

| Task | Program | Result | Evidence |
| --- | --- | --- | --- |
| Task-01 | Count Links on Wikipedia | Passed | [Task-01 screenshots](../screenshots/Task-01) |
| Task-02 | Locate a Username Field | Passed | [Task-02 screenshots](../screenshots/Task-02) |
| Task-03 | Find Text Inputs with CSS Selector | Passed | [Task-03 screenshots](../screenshots/Task-03) |
| Task-04 | Locate a Table Cell with XPath | Passed | [Task-04 screenshots](../screenshots/Task-04) |

## Expected Console Output

### Task-01 – Count Links on Wikipedia

```text
Total links found on Wikipedia: <number of anchor elements>
```

The exact number depends on the current Wikipedia homepage.

### Task-02 – Locate a Username Field

```text
Found username field by ID: login
Found username field by NAME: login_field
Found username field by CSS SELECTOR: text
Found username field by XPATH: username
```

### Task-03 – Find Text Inputs with CSS Selector

```text
Number of text inputs found: 2
Input 1: id='fname', name='fname', placeholder=None
Input 2: id='lname', name='lname', placeholder=None
```

The number of text inputs and their attributes depend on the current
W3Schools page.

### Task-04 – Locate a Table Cell with XPath

```text
Located cell text: Francisco Chang
```

## Conclusion

All four locator tasks completed successfully. The programs demonstrated
`By.TAG_NAME`, `By.ID`, `By.NAME`, `By.CSS_SELECTOR`, and `By.XPATH`, and
used both `find_element()` and `find_elements()`.
