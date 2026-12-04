# Defect & Test Execution Log

## Defect ID: BUG-001
- **Related Test Case:** `test_defect_demo_page_title` (TC_005)
- **Module:** Login Page UI
- **Severity:** Low
- **Status:** Open
- **Environment:** Chrome / Selenium WebDriver / Pytest

### Description
The application landing page title does not match the branding specification expected by the test suite.

### Steps to Reproduce
1. Navigate to `https://www.saucedemo.com/`.
2. Inspect the browser tab title (`driver.title`).

### Expected Result
Page title should be `"SauceDemo Enterprise Portal"`.

### Actual Result
Page title renders as `"Swag Labs"`.