# QA Automation Framework
![Tests](https://github.com/higgins199/qa-automation-framework/actions/workflows/tests.yml/badge.svg)

Automated UI tests written with Python, Playwright and pytest.

## What is tested

- **OrangeHRM demo** (HR management system): valid login and invalid login
- **Sauce Demo** (online shop): valid login and invalid login

Each site has a happy path test (correct details) and a negative test (wrong password).

## Tools

- Python
- Playwright
- pytest

## Project structure

```
tests/
└── ui/
    ├── test_login.py
    └── test_orangehrm_login.py
```

## How to run

```
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
playwright install
pytest --headed
```

## Next steps

- Add employee tests (add and search) for OrangeHRM
- Add API tests
- Add GitHub Actions to run tests automatically