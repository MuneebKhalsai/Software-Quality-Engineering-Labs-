# Lab 04 – Result Report

## Environment

- Python 3
- Selenium WebDriver
- Google Chrome
- Windows

## Task Results

| Task | Program | Result | Evidence |
| --- | --- | --- | --- |
| Task-01 | Simple Alert | Passed | [all-tasks screenshots](../screenshots/all-tasks) |
| Task-02 | Confirm Dialog | Passed | [all-tasks screenshots](../screenshots/all-tasks) |
| Task-03 | Prompt Dialog | Passed | [all-tasks screenshots](../screenshots/all-tasks) |

The original completed solution handles all three dialog types in a single
program, so one set of code and output screenshots covers Tasks 01–03.

## Expected Console Output

### Task-01 – Simple Alert

```text
Alert text: You clicked a button
Alert accepted.
```

### Task-02 – Confirm Dialog

```text
Confirm text: Do you confirm action?
Confirm dialog dismissed (Cancel).
Page result: You selected Cancel
```

### Task-03 – Prompt Dialog

```text
Prompt message: Please enter your name
Prompt response: You entered Muhammad Muneeb
```

## Conclusion

All three JavaScript dialog types were handled successfully. The program
switched to the alert context with `driver.switch_to.alert`, read the alert
text, accepted or dismissed the dialog, and verified the response displayed
on the webpage.
