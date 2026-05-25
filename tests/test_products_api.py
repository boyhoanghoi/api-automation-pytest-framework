import pytest

from utils.assertions import (
    assert_field_equals,
    assert_field_exists,
    assert_json_schema,
    assert_response_time,
    assert_status_code,
)
from utils.data_loader import load_schema, load_test_data


@pytest.mark.smoke
@pytest.mark.products
def test_get_all_products(api_client):
    response = api_client.get("/products", params={"limit": 10})

    assert_status_code(response, 200)
    assert_response_time(response)

    response_json = response.json()

    assert_field_exists(response_json, "products")
    assert_field_exists(response_json, "total")
    assert len(response_json["products"]) == 10


@pytest.mark.smoke
@pytest.mark.products
def test_get_single_product_by_id(api_client):
    response = api_client.get("/products/1")

    assert_status_code(response, 200)
    assert_response_time(response)

    response_json = response.json()
    product_schema = load_schema("product_schema.json")

    assert_json_schema(response_json, product_schema)
    assert_field_equals(response_json, "id", 1)


@pytest.mark.regression
@pytest.mark.products
def test_search_products_by_keyword(api_client):
    response = api_client.get("/products/search", params={"q": "phone"})

    assert_status_code(response, 200)
    assert_response_time(response)

    response_json = response.json()

    assert_field_exists(response_json, "products")
    assert len(response_json["products"]) > 0


@pytest.mark.regression
@pytest.mark.products
def test_create_product(api_client):
    product_data = load_test_data("products.json")["create_product"]

    response = api_client.post("/products/add", json_body=product_data)

    assert_status_code(response, 201)
    assert_response_time(response)

    response_json = response.json()

    assert_field_exists(response_json, "id")
    assert_field_equals(response_json, "title", product_data["title"])
    assert_field_equals(response_json, "price", product_data["price"])


@pytest.mark.regression
@pytest.mark.products
def test_update_product(api_client):
    product_data = load_test_data("products.json")["update_product"]

    response = api_client.put("/products/1", json_body=product_data)

    assert_status_code(response, 200)
    assert_response_time(response)

    response_json = response.json()

    assert_field_equals(response_json, "id", 1)
    assert_field_equals(response_json, "title", product_data["title"])
    assert_field_equals(response_json, "price", product_data["price"])


@pytest.mark.regression
@pytest.mark.products
def test_delete_product(api_client):
    response = api_client.delete("/products/1")

    assert_status_code(response, 200)
    assert_response_time(response)

    response_json = response.json()

    assert_field_equals(response_json, "id", 1)
    assert_field_equals(response_json, "isDeleted", True)


@pytest.mark.regression
@pytest.mark.products
def test_get_non_existing_product(api_client):
    response = api_client.get("/products/999999")

    assert_status_code(response, 404)
    assert_response_time(response)