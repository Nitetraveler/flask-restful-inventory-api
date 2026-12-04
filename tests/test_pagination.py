def test_pagination_first_page(client, make_item):
    for i in range(6):
        make_item(name=f"Item {i}")

    response = client.get("/api/items?page=1&per_page=2")
    assert response.status_code == 200

    body = response.get_json()
    assert body["count"] == 2
    assert body["page"] == 1
    assert body["per_page"] == 2
    assert body["pages"] == 3
    assert body["total"] == 6
    assert [i["name"] for i in body["items"]] == [
        "Item 0", "Item 1"
    ]


def test_pagination_second_page(client, make_item):
    for i in range(6):
        make_item(name=f"Item {i}")

    response = client.get("/api/items?page=2&per_page=2")
    assert response.status_code == 200

    body = response.get_json()
    assert body["page"] == 2
    assert body["total"] == 6
    assert [i["name"] for i in body["items"]] == [
        "Item 2", "Item 3"
    ]


def test_pagination_defaults(client, make_item):
    make_item(name="Default")
    body = client.get("/api/items").get_json()

    assert body["page"] == 1
    assert body["per_page"] == 20
    assert body["total"] == 1


def test_pagination_out_of_range(client, make_item):
    make_item(name="Only item")

    response = client.get("/api/items?page=99&per_page=2")
    assert response.status_code == 404
    assert response.is_json


def test_pagination_invalid_parameters(client):
    for query in (
        "page=abc",
        "per_page=abc",
        "page=0",
        "page=-1",
        "per_page=0",
        "per_page=101",
    ):
        response = client.get(f"/api/items?{query}")
        assert response.status_code == 400
        assert response.is_json


def test_pagination_category_filter(client, make_item):
    for i in range(5):
        make_item(name=f"Network {i}", category="network")

    make_item(name="Laptop", category="laptops")

    response = client.get(
        "/api/items?category=network&page=2&per_page=2"
    )

    assert response.status_code == 200
    body = response.get_json()

    assert body["total"] == 5
    assert body["pages"] == 3
    assert body["count"] == 2
    assert all(i["category"] == "network" for i in body["items"])
