# Lab 05 – Result Report

## Environment

- Python 3
- Selenium WebDriver
- Google Chrome
- Windows

## Task Results

| Task | Program | Result | Evidence |
| --- | --- | --- | --- |
| Task-01 | Explicit Wait | Passed | [Task-01 screenshots](../screenshots/Task-01) |
| Task-02 | Implicit Wait vs Explicit Wait | Passed | [Task-02 screenshots](../screenshots/Task-02) |

## Expected Console Output

### Task-01 – Explicit Wait

```text
Clicked the 'enableAfter' button after it became clickable.
Color change element visible: Color Change
Delayed element visible: Visible After 5 Seconds
```

### Task-02 – Implicit Wait vs Explicit Wait

```text
=== Implicit wait ===
[Implicit] enableAfter returned in 0.0Xs; enabled=False
[Implicit] visibleAfter located in 5.0Xs; text='Visible After 5 Seconds'

=== Explicit wait ===
[Explicit] enableAfter became clickable in 5.0Xs
[Explicit] visibleAfter became visible in 0.0Xs; text='Visible After 5 Seconds'

=== Comparison ===
enableAfter  : implicit returned immediately (present but disabled);
               explicit waited until clickable.
visibleAfter : implicit and explicit both waited for the delayed element.
```

The measured times depend on the machine and network speed. The key
difference is that the implicit wait is a global polling setting, while the
explicit wait targets a specific condition such as visibility or
clickability.

## Conclusion

Both waiting mechanisms were used successfully. Explicit waits were more
precise because they waited for the exact condition required before the
interaction, while the implicit wait applied globally to element lookups.
