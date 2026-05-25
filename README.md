# API Automation Pytest Framework

This project is a REST API automation testing framework built with Python, Requests, Pytest, JSON Schema validation, logging, and pytest-html reports.

The project uses DummyJSON as the public API under test.

## Application Under Test

DummyJSON: https://dummyjson.com

## Tech Stack

- Python
- Requests
- Pytest
- JSON Schema
- pytest-html
- Logging
- JSON test data
## Demo Evidence

### Local Test Execution

![Local Test Execution](assets/test-result-terminal.png)

### Pytest HTML Report

![Pytest HTML Report](assets/html-report.png)
## Key Features

- Reusable API client wrapper
- GET, POST, PUT, DELETE API testing
- Status code validation
- Response body validation
- JSON schema validation
- Response time validation
- Positive and negative API test cases
- Data-driven authentication test
- pytest-html report generation
- Logging to `logs/api_automation.log`

## Project Structure

```text
api-automation-pytest-framework/
├── clients/
│   └── api_client.py
├── config/
│   └── settings.py
├── docs/
├── logs/
├── reports/
├── schemas/
│   ├── auth_schema.json
│   ├── product_schema.json
│   └── user_schema.json
├── test_data/
│   ├── products.json
│   └── users.json
├── tests/
│   ├── test_auth_api.py
│   ├── test_products_api.py
│   └── test_users_api.py
├── utils/
│   ├── assertions.py
│   ├── data_loader.py
│   └── logger.py
├── conftest.py
├── pytest.ini
├── requirements.txt
└── README.md