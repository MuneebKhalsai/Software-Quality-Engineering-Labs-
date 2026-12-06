# Software Quality Engineering Labs

**Course:** Software Quality Engineering (SQE)  
**Student Name:** Muhammad Muneeb  
**Registration Number:** BSE-24F-604  
**Semester:** 5th Semester  
**Section:** B (SE 5B)  
**Department:** Software Engineering  
**University:** Sindh Madressatul Islam University  
**Lab Instructor:** Hassan Raza ([Hassan-Raza0](https://github.com/Hassan-Raza0))

## About This Repository

This repository contains all lab work completed for the Software Quality
Engineering course. The labs use **Python 3**, **Selenium WebDriver**, and
**Google Chrome** to automate web-browser interactions and verify the
behaviour of web applications.

Every lab is organised in the same way:

- `Tasks/` – one folder per assigned task, containing the Python source code
- `Output/screenshots/` – screenshots showing the code and the execution results
- `Output/results/` – a short result report for the lab
- `SQE-Lab-XX-Manual.docx` – the completed lab manual (where provided)

## Completed Labs

| Lab | Title | Tasks | Status |
| --- | --- | --- | --- |
| [Lab 01](Lab-01) | Launch Browser & Navigate URLs | 4 | Completed |
| [Lab 02](Lab-02) | Locating Web Elements | 4 | Completed |
| [Lab 03](Lab-03) | Interacting with Form Elements | 4 | Completed |
| [Lab 04](Lab-04) | Handling Alerts & Pop-ups | 3 | Completed |
| [Lab 05](Lab-05) | Waiting Mechanisms (Basic) | 2 | Completed |
| [Lab 06](Lab-06) | Capturing Screenshots | 3 | Completed |
| [Lab 07](Lab-07) | Form Validation and Error Messages | 3 | Completed |

### Lab Summaries

- **Lab 01 – Launch Browser & Navigate URLs:** launch Chrome with Selenium,
  open websites, read page titles and URLs, and use back, forward, refresh,
  and quit.
- **Lab 02 – Locating Web Elements:** locate elements using ID, name, class,
  tag name, link text, CSS selectors, and XPath.
- **Lab 03 – Interacting with Form Elements:** type and clear text, click
  checkboxes and radio buttons, and select dropdown options.
- **Lab 04 – Handling Alerts & Pop-ups:** handle JavaScript alert, confirm,
  and prompt dialogs and verify the page response.
- **Lab 05 – Waiting Mechanisms (Basic):** use implicit and explicit waits
  for dynamic web elements and compare their behaviour.
- **Lab 06 – Capturing Screenshots:** capture full-page screenshots, element
  screenshots, and automatic screenshots when a test fails.
- **Lab 07 – Form Validation and Error Messages:** trigger required-field
  validation, check invalid input formats, and verify application error
  messages.

## Repository Structure

```text
Software-Quality-Engineering-Labs/
│
├── README.md
├── requirements.txt
├── .gitignore
│
├── Lab-01/
│   ├── SQE-Lab-01-Manual.docx
│   ├── Tasks/
│   │   ├── Task-01/
│   │   ├── Task-02/
│   │   ├── Task-03/
│   │   └── Task-04/
│   └── Output/
│       ├── screenshots/
│       └── results/
│
├── Lab-02/
│   ├── SQE-Lab-02-Manual.docx
│   ├── Tasks/
│   │   ├── Task-01/
│   │   ├── Task-02/
│   │   ├── Task-03/
│   │   └── Task-04/
│   └── Output/
│       ├── screenshots/
│       └── results/
│
├── Lab-03/
│   ├── SQE-Lab-03-Manual.docx
│   ├── Tasks/
│   │   ├── Task-01/
│   │   ├── Task-02/
│   │   ├── Task-03/
│   │   └── Task-04/
│   └── Output/
│       ├── screenshots/
│       └── results/
│
├── Lab-04/
│   ├── SQE-Lab-04-Manual.docx
│   ├── Tasks/
│   │   ├── Task-01/
│   │   ├── Task-02/
│   │   └── Task-03/
│   └── Output/
│       ├── screenshots/
│       └── results/
│
├── Lab-05/
│   ├── SQE-Lab-05-Manual.docx
│   ├── Tasks/
│   │   ├── Task-01/
│   │   └── Task-02/
│   └── Output/
│       ├── screenshots/
│       └── results/
│
├── Lab-06/
│   ├── Tasks/
│   │   ├── Task-01/
│   │   ├── Task-02/
│   │   └── Task-03/
│   └── Output/
│       ├── screenshots/
│       └── results/
│
└── Lab-07/
    ├── Tasks/
    │   ├── Task-01/
    │   ├── Task-02/
    │   └── Task-03/
    └── Output/
        ├── screenshots/
        └── results/
```

## Tools Used

- Python 3
- Selenium WebDriver
- Google Chrome
- Selenium Manager (automatically manages the Chrome driver)
- Visual Studio Code

## Setup

Install or update Selenium:

```bash
python -m pip install -U selenium
```

Alternatively, install the pinned dependency from this repository:

```bash
python -m pip install -r requirements.txt
```

## How to Run a Task

Open a terminal in the folder that contains the task file and run it:

```bash
cd Lab-01/Tasks/Task-01
python task-01-three-website-navigation.py
```

Replace the lab, task, and file name with the task you want to run. Every
task is a standalone Python program.

> **Note:** The scripts automate live public websites. Page structure and
> page titles may change over time, so run them with an internet connection
> and an up-to-date Chrome browser.

## Output and Screenshots

Screenshots for every task are stored under:

```text
Lab-XX/Output/screenshots/Task-YY/
```

Each task folder contains the relevant execution screenshots and terminal
output screenshots. Result reports are stored under
`Lab-XX/Output/results/`.

## Lab Instructor

**Hassan Raza**  
GitHub: [https://github.com/Hassan-Raza0](https://github.com/Hassan-Raza0)
