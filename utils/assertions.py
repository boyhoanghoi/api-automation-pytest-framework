from jsonschema import validate

from config.settings import MAX_RESPONSE_TIME_MS


def assert_status_code(response, expected_status_code: int) -> None:
    assert response.status_code == expected_status_code, (
        f"Expected status code {expected_status_code}, "
        f"but got {response.status_code}. Response: {response.text}"
    )


def assert_response_time(response, max_time_ms: int = MAX_RESPONSE_TIME_MS) -> None:
    response_time_ms = response.elapsed.total_seconds() * 1000
    assert response_time_ms <= max_time_ms, (
        f"Expected response time <= {max_time_ms}ms, "
        f"but got {response_time_ms:.2f}ms"
    )


def assert_json_schema(response_json: dict, schema: dict) -> None:
    validate(instance=response_json, schema=schema)


def assert_field_exists(response_json: dict, field_name: str) -> None:
    assert field_name in response_json, f"Missing field: {field_name}"


def assert_field_equals(response_json: dict, field_name: str, expected_value) -> None:
    actual_value = response_json.get(field_name)
    assert actual_value == expected_value, (
        f"Expected {field_name}={expected_value}, but got {actual_value}"
    )