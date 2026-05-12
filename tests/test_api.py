"""
Phase 6 — API Testing using JSONPlaceholder (https://jsonplaceholder.typicode.com)
Free, open, no auth required. Simulates a real e-commerce backend REST API.

Endpoints tested (mapped to e-commerce context):
  GET    /users        → list customers
  GET    /users/1      → single customer
  GET    /users/9999   → customer not found
  POST   /posts        → create order
  GET    /posts        → list orders
  GET    /posts/1      → single order
  PUT    /posts/1      → update order
  PATCH  /posts/1      → partial update order
  DELETE /posts/1      → cancel order
"""
import requests
import pytest

BASE_URL = "https://jsonplaceholder.typicode.com"


class TestAPI:

    # ── Customer (User) Endpoints ──────────────────────────────────────────────

    def test_get_customers_returns_200(self):
        """TC029 - GET /users should return 200 with a list."""
        r = requests.get(f"{BASE_URL}/users")
        assert r.status_code == 200
        data = r.json()
        assert isinstance(data, list) and len(data) > 0

    def test_get_single_customer(self):
        """TC030 - GET /users/1 should return customer with id=1."""
        r = requests.get(f"{BASE_URL}/users/1")
        assert r.status_code == 200
        user = r.json()
        assert user["id"] == 1
        assert "name" in user and "email" in user

    def test_customer_not_found(self):
        """TC031 - GET /users/9999 should return 404."""
        r = requests.get(f"{BASE_URL}/users/9999")
        assert r.status_code == 404

    def test_customer_email_format(self):
        """TC032 - Every customer should have a valid email (contains @)."""
        r = requests.get(f"{BASE_URL}/users")
        for user in r.json():
            assert "@" in user["email"], f"Invalid email for user {user['id']}: {user['email']}"

    # ── Order (Post) Endpoints ─────────────────────────────────────────────────

    def test_create_order(self):
        """TC033 - POST /posts should return 201 with created resource."""
        payload = {"title": "New Order", "body": "2x Sauce Labs Backpack", "userId": 1}
        r = requests.post(f"{BASE_URL}/posts", json=payload)
        assert r.status_code == 201
        data = r.json()
        assert data["title"] == "New Order"
        assert data["userId"] == 1
        assert "id" in data

    def test_get_orders_list(self):
        """TC034 - GET /posts should return 200 with a list of orders."""
        r = requests.get(f"{BASE_URL}/posts")
        assert r.status_code == 200
        orders = r.json()
        assert isinstance(orders, list) and len(orders) > 0

    def test_get_single_order(self):
        """TC035 - GET /posts/1 should return order with id=1."""
        r = requests.get(f"{BASE_URL}/posts/1")
        assert r.status_code == 200
        assert r.json()["id"] == 1

    def test_update_order_put(self):
        """TC036 - PUT /posts/1 should return 200 with updated data."""
        payload = {"id": 1, "title": "Updated Order", "body": "1x Bolt T-Shirt", "userId": 1}
        r = requests.put(f"{BASE_URL}/posts/1", json=payload)
        assert r.status_code == 200
        assert r.json()["title"] == "Updated Order"

    def test_update_order_patch(self):
        """TC037 - PATCH /posts/1 should return 200 with partial update."""
        r = requests.patch(f"{BASE_URL}/posts/1", json={"title": "Patched Order"})
        assert r.status_code == 200
        assert r.json()["title"] == "Patched Order"

    def test_delete_order(self):
        """TC038 - DELETE /posts/1 should return 200."""
        r = requests.delete(f"{BASE_URL}/posts/1")
        assert r.status_code == 200

    # ── Non-functional ─────────────────────────────────────────────────────────

    def test_response_time_under_5s(self):
        """TC039 - API response time should be under 5 seconds."""
        r = requests.get(f"{BASE_URL}/users")
        assert r.elapsed.total_seconds() < 5.0, f"Too slow: {r.elapsed.total_seconds():.2f}s"

    def test_content_type_is_json(self):
        """TC040 - Response Content-Type should be application/json."""
        r = requests.get(f"{BASE_URL}/users")
        assert "application/json" in r.headers.get("Content-Type", "")
