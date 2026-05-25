# API Test Plan

## Objective

Validate DummyJSON REST API endpoints using automated API tests.

## Scope

### In Scope

- Authentication API
- Products API
- Users API
- Status code validation
- Response body validation
- JSON schema validation
- Response time validation
- Positive and negative API scenarios

### Out of Scope

- Database validation
- Security penetration testing
- Load testing
- Real payment or production API testing

## Test Approach

API automation is implemented using Python, Requests, Pytest, and JSON Schema validation.

The framework uses a reusable API client to send HTTP requests and shared assertion utilities to validate API responses.

## Test Types

- Smoke Testing
- Regression Testing
- Positive Testing
- Negative Testing
- Contract Testing using JSON Schema

## Test Environment

- Language: Python
- Test Framework: Pytest
- HTTP Client: Requests
- Report: pytest-html
- API Under Test: DummyJSON

## Entry Criteria

- API service is reachable
- Test data is available
- Required Python packages are installed

## Exit Criteria

- All smoke tests pass
- Critical regression tests pass
- HTML report is generated
- Failed cases are analyzed