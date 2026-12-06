# Lab 07 – Form Validation and Error Messages

**Course:** Software Quality Engineering (SQE)  
**Student:** Muhammad Muneeb (BSE-24F-604)  
**Lab Instructor:** Hassan Raza

## Objective

Practise verifying client-side form validation with Selenium: trigger
required-field validation, check invalid input formats, read HTML5
validation messages, and verify application error messages.

## Tasks

| Task | Description | Source code |
| --- | --- | --- |
| Task-01 | Submit the DemoQA practice form with empty required fields and print the border colours and validation messages | [task-01-empty-form-validation.py](Tasks/Task-01/task-01-empty-form-validation.py) |
| Task-02 | Enter alphabetic text in the mobile field, check the invalid state, then replace it with a valid number | [task-02-invalid-phone-validation.py](Tasks/Task-02/task-02-invalid-phone-validation.py) |
| Task-03 | Submit mismatched passwords on the registration page and verify the application error message | [task-03-password-mismatch-validation.py](Tasks/Task-03/task-03-password-mismatch-validation.py) |

## How to Run

```bash
cd Lab-07/Tasks/Task-01
python task-01-empty-form-validation.py
```

Run the other tasks in the same way from their own folders.

## Output

Screenshots for each task are stored in
[Output/screenshots](Output/screenshots). The result report is in
[Output/results/lab-07-results.md](Output/results/lab-07-results.md).
