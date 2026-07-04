Note: GitHub Copilot Chat did not provide an export option for the full conversation history. The following is a reconstructed transcript of the prompts and follow-up discussions used while completing the assignment.

Conversation 1 – Project Structure

User:

Generate a professional Playwright + Python project structure for this assignment.

Include:

README.md

docs folder

tests/ui/pages

tests/ui/tests

tests/ui/config

tests/api/tests

requirements.txt

Copilot:

Generated the initial folder structure and suggested using Page Object Model.

User:

Can you make the structure scalable and suitable for interview-quality automation framework standards?

Copilot:

Updated the structure with reusable utilities, fixtures, and configuration separation.

Conversation 2 – Requirement Analysis and Documentation

User:

Analyze the assignment requirements and generate a requirement analysis document.

Include functional requirements, non-functional requirements, assumptions, risks, dependencies, and acceptance criteria.

Copilot:

Generated the initial requirement analysis.

User:

The assignment mentions configurable filtering modes. Add that as a separate requirement and include risks related to backend configuration mismatch.

Copilot:

Updated the document accordingly.

Conversation 3 – Test Scenarios

User:

Generate the top 10 test scenarios ranked by risk.

Include scenario, risk level, and justification.

Copilot:

Generated the initial list.
User:

Move backend contract validation and successful form submission to the highest risk category because data persistence is more critical than UI filtering.

Copilot:

Re-ranked the scenarios.

Conversation 4 – Defect Identification

User:

Compare the given API response against FR-05 and identify every discrepancy.

Copilot:

Identified locale format and completed field type issues.

User:

You missed the timezone requirement. The response uses UTC timestamps ending with Z, but the requirement states user local time in IST.

Copilot:

Added the timezone discrepancy and updated severity.

Conversation 5 – Manual Test Cases

User:

Generate 10 detailed manual test cases.

Each must include:

Test Case ID

Title

Preconditions

Test Data

Steps

Expected Result

Requirement Mapping

Copilot:

Generated the initial test cases.

User:

Add API verification steps to the successful submission test case and include validation of persisted fields.

Copilot:

Updated the test case with API validation.

Conversation 6 – UI Automation Framework

User:

Generate a reusable Playwright Page Object Model class for the autocomplete form.

Copilot:

Generated locators and methods.

User:

Replace hardcoded waits with Playwright locator assertions and add methods for Enter and Escape key handling.

Copilot:

Refactored the page object to use explicit assertions
Conversation 7 – UI Test Scripts

User:

Generate Playwright tests covering:

Tab navigation

Keyboard interaction

Suggestion filtering

Suggestion selection

Form submission

Success and error messages

Copilot:

Generated the initial UI tests.

User:

Can you organize them using pytest fixtures and descriptive test names?

Copilot:

Updated the test structure.

Conversation 8 – API Automation

User:

Generate API automation tests using pytest.

Validate:

Response schema

Data types

Timestamp format

IETF locale format

Suggestion list contents

Negative scenarios

Copilot:

Generated the API tests.

User:

The assignment does not provide a real backend endpoint. Can you convert these tests to use mocked HTTP responses instead of relying on a live server?

Copilot:

Replaced live API calls with mocked responses using the responses library.

Conversation 9 – Framework Troubleshooting

User:

My API tests are being skipped because API_BASE_URL is not configured. Since the tests use mocked responses, should they still require a live endpoint?

Copilot:

Explained that mocked tests do not require a real backend and suggested removing unnecessary skip conditions.

Conversation 10 – README and Submission

User:

Generate a professional README with installation, execution steps, and framework design explanation.

Copilot:

Generated the README.

User:

Add a note explaining that API tests are executed with mocked responses because the assignment does not provide a live backend endpoint.

Copilot:

Updated the README accordingly
AI Usage Summary

Area

	

How AI Was Used




Project Structure

	

Generated initial scalable automation framework structure




Documentation

	

Generated requirement analysis, scenarios, defects, and test cases




UI Automation

	

Generated Page Object Model and Playwright tests




API Automation

	

Generated schema validation and mocked API tests




README

	

Generated setup and execution instructions




Code Review

	

Improved maintainability, assertions, and reusability

Human Modifications Performed

Corrected timezone validation to account for the requirement that timestamps represent the user's local time.

Refactored API tests to use mocked responses instead of a non-existent live backend endpoint.

Re-ranked test scenarios to prioritize data persistence and backend contract validation.

Replaced hardcoded waits in UI automation with Playwright locator assertions.

AI Limitations Observed

Initially assumed a live backend API existed even though the assignment only provided a placeholder URL.

Missed the local timezone requirement during the first defect analysis.

Generated some unnecessary hardcoded values that were later refactored into reusable configuration constants.

How to run tests (offline, recommended)

PowerShell:
```powershell
python -m pip install -r requirements.txt
$Env:PYTHONPATH = 'C:\Users\prave\OneDrive\Documents\Python\SDET Practical Assignment'
& 'C:\Users\prave\AppData\Local\Python\pythoncore-3.14-64\python.exe' -m pytest tests/api/tests/test_api.py -q
```

cmd.exe:
```cmd
python -m pip install -r requirements.txt
set PYTHONPATH=C:\Users\prave\OneDrive\Documents\Python\SDET Practical Assignment
C:\Users\prave\AppData\Local\Python\pythoncore-3.14-64\python.exe -m pytest tests\api\tests\test_api.py -q
```

Optional: run UI tests (disabled by default)

PowerShell:
```powershell
python -m pip install -r requirements.txt
python -m playwright install
$Env:RUN_UI_TESTS = '1'
$Env:PYTHONPATH = 'C:\Users\prave\OneDrive\Documents\Python\SDET Practical Assignment'
& 'C:\Users\prave\AppData\Local\Python\pythoncore-3.14-64\python.exe' -m pytest tests/ui -q
```
