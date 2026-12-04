# Expense Tracker: UI Test Automation (pytest + Selenium + POM)

![CI](https://github.com/misss-bah/sqe-ui-automation/actions/workflows/tests.yml/badge.svg)

Automated unit and browser (UI) tests for an existing Flask web application.

## About the application
The application under test is **Flask_Expense_Tracker** by RCcoders
(https://github.com/RCcoders/Flask_Expense_Tracker), used under its MIT license
(see `LICENSE`). `app.py`, `templates/`, and `static/` are the original author's work.
Everything under `tests/` and `.github/` is this project's work. The original
README is kept in `docs/ORIGINAL_APP_README.md`.

The app lets a user register, log in, add income and expense transactions, edit and
delete them, view a history table, and see income, expense, and balance totals.

## Tools
Python 3.12, pytest, Selenium WebDriver (Chrome), Git, GitHub (issues, pull
requests), GitHub Actions.

## Setup
Requires Python 3.12 and Google Chrome.

```bash
python3.12 -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt -r requirements-dev.txt
```

Run the app locally (http://127.0.0.1:5000):
```bash
python app.py
```

## Running the tests
```bash
python -m pytest                 # everything (34 tests)
python -m pytest tests/unit      # unit tests only
python -m pytest tests/ui        # Selenium UI tests only
```
- **Unit tests** use Flask's test client with a throwaway SQLite database per test.
- **UI tests** start the app on a local port with a temporary database through the
  `live_server` fixture and drive headless Chrome through the `driver` fixture.

## Project structure
```
app.py, templates/, static/    original application
tests/
  conftest files               fixtures (app, client, live server, browser driver)
  unit/                        test_auth.py, test_transactions.py, test_totals.py
  ui/                          test_ui_workflows.py (assertions only)
  pages/                       one page object per page
    base_page.py               shared waits, click, type helpers
    login_page.py, register_page.py, dashboard_page.py,
    add_transaction_page.py, history_page.py, edit_page.py
.github/workflows/tests.yml    CI workflow
```

## Page Object Model
Each page of the app has a class in `tests/pages/` that holds that page's locators
and actions (for example `LoginPage.login(username, password)`). Test files only
call page methods and make assertions, so a change to the HTML means editing one
page object, not every test. All waiting is explicit (`WebDriverWait`) and lives
in `BasePage`.

## Adding tests
- **New unit test:** add a function to a file in `tests/unit/` and use the
  `client` or `logged_in_client` fixture.
- **New UI test:** add a function to `tests/ui/` that takes the `driver` and
  `live_server` fixtures and uses page objects.
- **New page:** create `tests/pages/<name>_page.py`, subclass `BasePage`, and
  define the locators and actions for that page.

## Continuous integration
`.github/workflows/tests.yml` installs the dependencies and runs the unit tests
and the Selenium tests on every push to `main` and on every pull request into
`main`. Screenshots from failed UI tests are uploaded as an artifact.

## Findings from testing the application
- **No feedback on the login and register pages.** The app flashes messages such as
  "Invalid login credentials." and "Registration successful!", but `login.html` and
  `register.html` never display them, so the user sees nothing.
- **Stale messages appear later.** The unread message stays in the session and shows
  up on the next page that displays flashes, for example the history page after a
  successful login.
- **No server-side validation of the amount.** A non-numeric amount raises a
  `ValueError` (HTTP 500). Only the browser's form validation prevents it.
- **Session secret changes on restart.** `app.secret_key` is generated with
  `os.urandom`, so every restart logs all users out.

## Project management
Work was tracked with GitHub Issues and delivered through feature branches and pull
requests, with CI running on each pull request.
