# Lab 02 – Locating Web Elements

**Course:** Software Quality Engineering (SQE)  
**Student:** Muhammad Muneeb (BSE-24F-604)  
**Lab Instructor:** Hassan Raza

## Objective

Understand Selenium locator strategies and locate web elements using ID,
name, class name, tag name, link text, partial link text, CSS selectors,
and XPath. Use both `find_element()` and `find_elements()`.

## Tasks

| Task | Exercise | Description | Source code |
| --- | --- | --- | --- |
| Task-01 | Exercise 3 | Count all anchor links on the Wikipedia homepage with `By.TAG_NAME` | [task-01-count-links-wikipedia.py](Tasks/Task-01/task-01-count-links-wikipedia.py) |
| Task-02 | Exercise 4 | Locate a username field using four different locator strategies | [task-02-locate-username-field.py](Tasks/Task-02/task-02-locate-username-field.py) |
| Task-03 | Exercise 5 | Find every text input on a form page with a CSS selector | [task-03-text-inputs-css.py](Tasks/Task-03/task-03-text-inputs-css.py) |
| Task-04 | Exercise 6 | Locate the 2nd cell of the 3rd row in a table using XPath | [task-04-table-cell-xpath.py](Tasks/Task-04/task-04-table-cell-xpath.py) |

## How to Run

```bash
cd Lab-02/Tasks/Task-01
python task-01-count-links-wikipedia.py
```

Run the other tasks in the same way from their own folders.

## Output

Screenshots for each task are stored in
[Output/screenshots](Output/screenshots). The result report is in
[Output/results/lab-02-results.md](Output/results/lab-02-results.md).
