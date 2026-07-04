# Project Overview

# Project Structure

# Prerequisites

# Installation

# Running UI Tests
UI tests are disabled by default to avoid requiring Playwright browsers and a live UI during standard test runs. To run UI tests locally, set the `RUN_UI_TESTS` environment variable and ensure Playwright browsers are installed.

PowerShell:
```powershell
python -m pip install -r requirements.txt
python -m playwright install
$Env:RUN_UI_TESTS = '1'
$Env:PYTHONPATH = 'C:\Users\prave\OneDrive\Documents\Python\SDET Practical Assignment'
& 'C:\Users\prave\AppData\Local\Python\pythoncore-3.14-64\python.exe' -m pytest tests/ui -q
```

cmd.exe:
```cmd
python -m pip install -r requirements.txt
python -m playwright install
set RUN_UI_TESTS=1
set PYTHONPATH=C:\Users\prave\OneDrive\Documents\Python\SDET Practical Assignment
C:\Users\prave\AppData\Local\Python\pythoncore-3.14-64\python.exe -m pytest tests\ui -q
```

# Running API Tests
You can run API tests in two ways: using an included lightweight mock server, or using the built-in `responses` mocks so tests run offline.

1) Run against the mock server (useful for manual end-to-end verification):

PowerShell:
```powershell
python -m pip install -r requirements.txt
python tests/api/mock_server.py
# In a separate shell:
$Env:API_BASE_URL = 'http://localhost:8000/api/submit'
$Env:PYTHONPATH = 'C:\Users\prave\OneDrive\Documents\Python\SDET Practical Assignment'
& 'C:\Users\prave\AppData\Local\Python\pythoncore-3.14-64\python.exe' -m pytest tests/api/tests/test_api.py -q
```

cmd.exe:
```cmd
python -m pip install -r requirements.txt
python tests\api\mock_server.py
set API_BASE_URL=http://localhost:8000/api/submit
set PYTHONPATH=C:\Users\prave\OneDrive\Documents\Python\SDET Practical Assignment
C:\Users\prave\AppData\Local\Python\pythoncore-3.14-64\python.exe -m pytest tests\api\tests\test_api.py -q
```

2) Run with `responses` mocks (fast, offline — recommended for CI and local quick runs):

PowerShell / cmd:
```powershell
python -m pip install -r requirements.txt
$Env:PYTHONPATH = 'C:\Users\prave\OneDrive\Documents\Python\SDET Practical Assignment'
& 'C:\Users\prave\AppData\Local\Python\pythoncore-3.14-64\python.exe' -m pytest tests/api/tests/test_api.py -q
```

Notes:
- The mock server listens on `localhost:8000` and mimics the FR-05 API contract.
- The tests are implemented to prefer `responses` mocks; the mock server is optional and useful for manual verification.

# AI Usage

# Author
