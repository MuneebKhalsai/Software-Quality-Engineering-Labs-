# Lab 03 – Result Report

## Environment

- Python 3
- Selenium WebDriver
- Google Chrome
- Windows

## Task Results

| Task | Program | Result | Evidence |
| --- | --- | --- | --- |
| Task-01 | Registration Form Basics | Passed | [Task-01 screenshots](../screenshots/Task-01) |
| Task-02 | Checkbox State Verification | Passed | [Task-02 screenshots](../screenshots/Task-02) |
| Task-03 | Radio Button Selection | Passed | [Task-03 screenshots](../screenshots/Task-03) |
| Task-04 | Dropdown Selection | Passed | [Task-04 screenshots](../screenshots/Task-04) |

## Expected Console Output

### Task-01 – Registration Form Basics

```text
First name: Muhammad
Last name: Muneeb
Email: muneeb@example.com
Mobile: 03012345465
Gender (Male) selected: True
```

### Task-02 – Checkbox State Verification

```text
Initial checkbox state: False
After first click: True
After second click: False
Returned to original state: True
```

### Task-03 – Radio Button Selection

```text
After selecting Male -> Male: True | Female: False | Other: False
After selecting Female -> Male: False | Female: True | Other: False
Number of selected gender options: 1
```

### Task-04 – Dropdown Selection

```text
Selected by visible text 'Purple': Purple
Selected by index 3: Yellow
Selected by value '6': Black
```

## Conclusion

All four form-interaction tasks completed successfully. The programs
demonstrated `send_keys()`, `clear()`, `click()`, `is_selected()`, and the
`Select` class, and verified the resulting state after each interaction.
