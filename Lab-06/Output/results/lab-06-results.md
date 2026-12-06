# Lab 06 – Result Report

## Environment

- Python 3
- Selenium WebDriver
- Google Chrome
- Windows

## Task Results

| Task | Program | Result | Evidence |
| --- | --- | --- | --- |
| Task-01 | Full-Page Screenshots | Passed | [Task-01 screenshots](../screenshots/Task-01) |
| Task-02 | Element Screenshot | Passed | [Task-02 screenshots](../screenshots/Task-02) |
| Task-03 | Screenshot on Test Failure | Passed (intentional failure) | [Task-03 screenshots](../screenshots/Task-03) |

## Recorded Output

### Task-01 – Full-Page Screenshots

```text
Screenshot 1 saved.
Screenshot 2 saved.
Screenshot 3 saved.
```

The saved images are `wikipedia_screenshot.png`, `python_screenshot.png`,
and `github_screenshot.png`.

### Task-02 – Element Screenshot

```text
Header screenshot saved.
```

The saved image is `header_screenshot.png`, which contains only the
python.org header element.

### Task-03 – Screenshot on Test Failure

```text
.. Screenshot saved: failure_test_wrong_title_<timestamp>.png
FAIL: test_wrong_title (__main__.ScreenshotTest)
Traceback (most recent call last):
  ...
AssertionError

Ran 3 tests in 20.853s

FAILED (failures=1)
```

The last test uses the wrong expected title on purpose. Its assertion fails,
and the program saves a timestamped screenshot before the failure is
reported, which demonstrates the screenshot-on-failure behaviour.

## Conclusion

All three screenshot tasks completed successfully. The program captured
full-page screenshots, an element-only screenshot, and a screenshot on test
failure.
