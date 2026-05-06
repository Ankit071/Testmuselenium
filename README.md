# Selenium 101 — Python Framework

A Page-Object-Model framework using **Selenium 4 + pytest** that automates the
three TestMu AI Selenium Playground scenarios.

## Project Structure

```
Seleniumproject/
├── config/
│   └── config.ini            # base_url, browser, timeouts, window size
├── framework/
│   ├── base/base_page.py     # reusable Selenium wrappers
│   ├── config/config.py      # config loader (ENV overrides via TEST_*)
│   ├── driver/driver_factory.py  # driver creation + log dump
│   └── utils/logger.py
├── pages/                    # Page Objects
│   ├── home_page.py
│   ├── simple_form_page.py
│   ├── drag_drop_sliders_page.py
│   └── input_form_page.py
├── tests/                    # pytest test cases (one per scenario)
├── artifacts/                # screenshots + browser/network logs (auto-generated)
├── reports/                  # pytest-html report (auto-generated)
├── conftest.py               # fixtures + screenshot/log hooks
├── pytest.ini
└── requirements.txt
```

## Setup

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

Selenium 4 ships with **Selenium Manager**, so no manual driver downloads are
needed (Chrome/Edge/Firefox are auto-resolved).

## Run

```powershell
# All scenarios
pytest

# Single scenario
pytest tests/test_scenario_1_simple_form.py

# Headless / different browser
pytest --headless --browser chrome
```

HTML report → `reports/report.html`
Screenshots on failure → `artifacts/screenshots/`
Network + browser console logs → `artifacts/logs/`

## Scenario Coverage

| # | Scenario              | Test File                                                       |
|---|-----------------------|-----------------------------------------------------------------|
| 1 | Simple Form Demo      | `tests/test_scenario_1_simple_form.py`                          |
| 2 | Drag & Drop Sliders   | `tests/test_scenario_2_drag_drop.py`                            |
| 3 | Input Form Submit     | `tests/test_scenario_3_input_form.py`                           |

## Locator Strategies Used

To meet the *"at least 3 different locators"* requirement, the page objects use:
`By.ID`, `By.NAME`, `By.CSS_SELECTOR`, `By.XPATH`, `By.LINK_TEXT`, and
`By.CLASS_NAME` across the suite.

## Network / Console Logs, Screenshots

* Chrome is started with `goog:loggingPrefs = {performance: ALL, browser: ALL}`
  and `perfLoggingPrefs = {enableNetwork: true, enablePage: true}`.
* After each test, all log types are dumped to `artifacts/logs/<test>_<type>.log.json`.
* On failure, a full-page screenshot is captured to `artifacts/screenshots/`.
