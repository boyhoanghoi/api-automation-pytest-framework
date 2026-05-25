import pytest

from utils.assertions import (
    assert_field_exists,
    assert_json_schema,
    assert_response_time,
    assert_status_code,
)
from utils.data_loader import load_schema, load_test_data


@pytest.mark.smoke
@pytest.mark.auth
def test_login_successfully(api_client):
    login_data = load_test_data("users.json")["valid_login"]

    response = api_client.post("/auth/login", json_body=login_data)

    assert_status_code(response, 200)
    assert_response_time(response)

    response_json = response.json()
    auth_schema = load_schema("auth_schema.json")

    assert_json_schema(response_json, auth_schema)
    assert_field_exists(response_json, "accessToken")
    assert_field_exists(response_json, "refreshToken")


@pytest.mark.regression
@pytest.mark.auth
@pytest.mark.parametrize(
    "username,password",
    [
        ("wrong_user", "emilyspass"),
        ("emilys", "wrong_password"),
        ("", "emilyspass"),
        ("emilys", ""),
    ],
)
def test_login_failed_with_invalid_credentials(api_client, username, password):
    response = api_client.post(
        "/auth/login",
        json_body={
            "username": username,
            "password": password,
        },
    )

    assert response.status_code in [400, 401]
    assert_response_time(response)

    response_json = response.json()
    assert_field_exists(response_json, "message")