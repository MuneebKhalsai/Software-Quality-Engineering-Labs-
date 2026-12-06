# Lab 01 – Result Report

## Environment

- Python 3
- Selenium WebDriver
- Google Chrome
- Windows

## Task Results

| Task | Program | Result | Evidence |
| --- | --- | --- | --- |
| Task-01 | Three Website Navigation | Passed | [Task-01 screenshots](../screenshots/Task-01) |
| Task-02 | Browser History | Passed | [Task-02 screenshots](../screenshots/Task-02) |
| Task-03 | Refresh Verification | Passed | [Task-03 screenshots](../screenshots/Task-03) |
| Task-04 | Complete Navigation Test | Passed | [Task-04 screenshots](../screenshots/Task-04) |

## Recorded Output

### Task-01 – Three Website Navigation

The submitted execution screenshot shows:

```text
Title GitHub • Change is constant. GitHub keeps you ahead. • GitHub • GitHub
Current Url https://github.com/
Title Google
Current Url https://www.google.com/
Title Checking your browser before accessing. Just a moment...
Current Url https://kidzifytoys.com/
After Back Title Google
After Back Title GitHub • Change is constant. GitHub keeps you ahead. • GitHub • GitHub
After Forward Title Google
After Forward Title Kids Toys Online in Pakistan | Kidzify Toys
```

### Task-02 – Browser History

The program opens three pages, calls `back()` twice, and prints the title
after the Back operations. It then calls `forward()` once and prints the
title again. The terminal screenshot confirms that the titles change as the
browser history is traversed.

### Task-03 – Refresh Verification

Expected console output:

```text
Title before refresh: Wikipedia
Title after refresh: Wikipedia
Title remained the same: True
```

### Task-04 – Complete Navigation Test

The submitted execution screenshot shows:

```text
First Site Title : Wikipedia
First Site URL: https://www.wikipedia.org/
Second Site Title : Just a moment...
Second Site URL: https://stackoverflow.com/questions
After Back Current Title : Wikipedia
After Forward Current Title : Just a moment...
After Refresh Current Title: Just a moment...
```

## Conclusion

All four navigation tasks completed successfully. The browser was launched,
pages were opened, the title and URL were read, and browser history,
refresh, and quit operations behaved as expected.
