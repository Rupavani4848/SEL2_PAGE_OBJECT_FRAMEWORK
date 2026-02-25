# SEL2_PAGE_OBJECT_FRAMEWORK

A structured Selenium + Pytest automation framework built using the Page Object Model (POM) design pattern with a clean src architecture. This project demonstrates how real QA teams design maintainable, scalable automation frameworks.

## Project Structure

SEL2_PAGE_OBJECT_FRAMEWORK/
│
├── src/
│   ├── pages/
│   │   ├── login_page.py
│   │   └── dashboard_page.py
│   │
│   ├── utils/
│   │   ├── driver_factory.py
│   │   ├── waits.py
│   │   └── decorators.py
│
├── tests/
│   └── test_login_flow.py
│
├── output/
│   ├── framework_summary.json
│   └── screenshots/
│
├── conftest.py
├── requirements.txt
└── README.md

## Features

- Page Object Model (POM)
- Clean separation of pages, tests, and utilities
- Reusable helper methods (wait_for, click, type_text)
- Pytest fixture for driver management
- Custom decorator for screenshot capture on failure
- Output proof file (framework_summary.json)
- Industry-standard src structure

## Installation

1. Clone the repository  
   git clone <your-repo-link>  
   cd SEL2_PAGE_OBJECT_FRAMEWORK  

2. Create virtual environment  
   python -m venv venv  
   venv\Scripts\activate  

3. Install dependencies  
   pip install -r requirements.txt  

## How to Run Tests

Run from project root directory:  
pytest -v  

Optional: Generate HTML report  
pytest --html=output/report.html  

## Test Cases Included

- Valid Login Test  
- Invalid Login Test  
- Logout Test  

Total Tests: 3  

## Pages Created

- LoginPage  
- DashboardPage  

## Reusable Helpers

- wait_for  
- click  
- type_text  

## Decorator Used

capture_screenshot_on_fail  

Screenshots are saved in:  
output/screenshots/  

## Output Proof File

output/framework_summary.json  

Example:

{
  "pagesCreated": ["LoginPage", "DashboardPage"],
  "testsCreated": 3,
  "decoratorUsed": "capture_screenshot_on_fail",
  "reusableHelpers": ["wait_for", "click", "type_text"]
}

## Author

Automation framework built as part of Selenium Page Object + Test Framework Builder module.
=======
# SEL2_PAGE_OBJECT_FRAMEWORK
