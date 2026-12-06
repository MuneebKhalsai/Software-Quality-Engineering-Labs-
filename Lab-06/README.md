# Lab 06 – Capturing Screenshots

**Course:** Software Quality Engineering (SQE)  
**Student:** Muhammad Muneeb (BSE-24F-604)  
**Lab Instructor:** Hassan Raza

## Objective

Learn how to capture browser screenshots with Selenium WebDriver:
full-page screenshots, screenshots of a single web element, and automatic
screenshots when a test fails.

## Tasks

| Task | Description | Source code |
| --- | --- | --- |
| Task-01 | Open three websites and save a full-page screenshot of each with `driver.save_screenshot()` | [task-01-capture-page-screenshots.py](Tasks/Task-01/task-01-capture-page-screenshots.py) |
| Task-02 | Locate the `<header>` element on python.org and capture only that element with `element.screenshot()` | [task-02-capture-element-screenshot.py](Tasks/Task-02/task-02-capture-element-screenshot.py) |
| Task-03 | Run `unittest` page-title checks and save a timestamped screenshot when an assertion fails | [task-03-screenshot-on-test-failure.py](Tasks/Task-03/task-03-screenshot-on-test-failure.py) |

## How to Run

```bash
cd Lab-06/Tasks/Task-01
python task-01-capture-page-screenshots.py
```

Run the other tasks in the same way from their own folders.

## Output

Screenshots for each task are stored in
[Output/screenshots](Output/screenshots). The result report is in
[Output/results/lab-06-results.md](Output/results/lab-06-results.md).
