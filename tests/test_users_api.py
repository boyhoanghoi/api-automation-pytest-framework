import pytest

from utils.assertions import (
    assert_field_equals,
    assert_field_exists,
    assert_json_schema,
    assert_response_time,
    assert_status_code,
)
from utils.data_loader import load_schema


@pytest.mark.smoke
@pytest.mark.users
def test_get_all_users(api_client):
    response = api_client.get("/users", params={"limit": 10})

    assert_status_code(response, 200)
    assert_response_time(response)

    response_json = response.json()

    assert_field_exists(response_json, "users")
    assert_field_exists(response_json, "total")
    assert len(response_json["users"]) == 10


@pytest.mark.smoke
@pytest.mark.users
def test_get_single_user_by_id(api_client):
    response = api_client.get("/users/1")

    assert_status_code(response, 200)
    assert_response_time(response)

    response_json = response.json()
    user_schema = load_schema("user_schema.json")

    assert_json_schema(response_json, user_schema)
    assert_field_equals(response_json, "id", 1)


@pytest.mark.regression
@pytest.mark.users
def test_search_users_by_name(api_client):
    response = api_client.get("/users/search", params={"q": "Emily"})

    assert_status_code(response, 200)
    assert_response_time(response)

    response_json = response.json()

    assert_field_exists(response_json, "users")
    assert len(response_json["users"]) > 0


@pytest.mark.regression
@pytest.mark.users
def test_get_non_existing_user(api_client):
    response = api_client.get("/users/999999")

    assert_status_code(response, 404)
    assert_response_time(response)