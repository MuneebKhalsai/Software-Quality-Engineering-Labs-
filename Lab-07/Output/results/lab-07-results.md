# Lab 07 – Result Report

## Environment

- Python 3
- Selenium WebDriver
- Google Chrome
- Windows

## Task Results

| Task | Program | Result | Evidence |
| --- | --- | --- | --- |
| Task-01 | Empty Required Field Validation | Passed | [Task-01 screenshots](../screenshots/Task-01) |
| Task-02 | Invalid Phone Number Validation | Passed | [Task-02 screenshots](../screenshots/Task-02) |
| Task-03 | Password Mismatch Validation | Passed | [Task-03 screenshots](../screenshots/Task-03) |

## Recorded Output

### Task-01 – Empty Required Field Validation

```text
First Name border color: rgb(220, 53, 69)
Last Name border color: rgb(220, 53, 69)
Mobile border color: rgb(220, 53, 69)
First Name message: Please fill out this field.
Last Name message: Please fill out this field.
Mobile message: Please fill out this field.
```

### Task-02 – Invalid Phone Number Validation

```text
Value in phone field: abcdefghij
Border color (should be red): rgb(220, 53, 69)
Validation message: Please match the requested format.
Valid number entered: 0300123456
Border color (valid): rgb(176, 71, 72)
```

### Task-03 – Password Mismatch Validation

```text
Error message: Passwords do not match.
```

## Conclusion

All three validation tasks completed successfully. The programs verified
required-field validation, an invalid phone-number format, and a
password-mismatch error, and they confirmed the messages and border colours
shown by the applications.
