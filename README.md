# AI-Assisted Software Testing & Automation Framework

An end-to-end QA automation workflow combining **Google Gemini API** for automated test case generation with **Selenium**, **Pytest**, and **Postman** for UI, API, and System Integration Testing (SIT).

## Tech Stack
- **Language:** Python 3
- **GenAI:** Google Gemini API (`google-genai`)
- **UI Automation:** Selenium WebDriver
- **Test Runner & Reporting:** Pytest + `pytest-html`
- **API Testing:** Postman

## How to Run
1. Install dependencies: `pip install -r requirements.txt`
2. Add your API key to `.env` (`GEMINI_API_KEY=...`)
3. Generate test cases from requirements: `python generate_tests.py`
4. Run automated UI suite & generate HTML report:
   `pytest --html=reports/test_report.html --self-contained-html`