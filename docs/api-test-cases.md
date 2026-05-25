# API Test Case Matrix

| Test Case ID | Module | Scenario | Method | Endpoint | Expected Status | Type |
|---|---|---|---|---|---|---|
| TC_AUTH_001 | Auth | Login successfully | POST | /auth/login | 200 | Smoke |
| TC_AUTH_002 | Auth | Login with invalid username | POST | /auth/login | 400/401 | Regression |
| TC_AUTH_003 | Auth | Login with invalid password | POST | /auth/login | 400/401 | Regression |
| TC_PRODUCTS_001 | Products | Get all products | GET | /products | 200 | Smoke |
| TC_PRODUCTS_002 | Products | Get product by ID | GET | /products/1 | 200 | Smoke |
| TC_PRODUCTS_003 | Products | Search products by keyword | GET | /products/search?q=phone | 200 | Regression |
| TC_PRODUCTS_004 | Products | Create product | POST | /products/add | 201 | Regression |
| TC_PRODUCTS_005 | Products | Update product | PUT | /products/1 | 200 | Regression |
| TC_PRODUCTS_006 | Products | Delete product | DELETE | /products/1 | 200 | Regression |
| TC_PRODUCTS_007 | Products | Get non-existing product | GET | /products/999999 | 404 | Regression |
| TC_USERS_001 | Users | Get all users | GET | /users | 200 | Smoke |
| TC_USERS_002 | Users | Get user by ID | GET | /users/1 | 200 | Smoke |
| TC_USERS_003 | Users | Search users by name | GET | /users/search?q=Emily | 200 | Regression |
| TC_USERS_004 | Users | Get non-existing user | GET | /users/999999 | 404 | Regression |