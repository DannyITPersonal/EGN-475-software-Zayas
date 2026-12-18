import sqlite3

import pytest

from app import app
import db
from conftest import login


def test_home_page(client):
    response = client.get("/")
    assert response.status_code == 200


def test_menu_page(client):
    response = client.get("/menu")
    assert response.status_code == 200
    assert b"Caf\xc3\xa9 Calle Ocho Menu" in response.data


def test_customer_can_place_order(client):
    login(client, "ana")

    response = client.post(
        "/order/new",
        data={
            "customer": "Ana Torres",
            "item": "1",
            "quantity": "2",
        },
        follow_redirects=False,
    )

    assert response.status_code == 302
    assert response.headers["Location"] == "/orders"

    with app.app_context():
        order = db.get_db().execute(
            """
            SELECT orders.id, orders.customer_name, order_items.quantity
            FROM orders
            JOIN order_items ON order_items.order_id = orders.id
            WHERE orders.customer_name = ? AND order_items.menu_item_id = ?
            ORDER BY orders.id DESC
            LIMIT 1
            """,
            ("Ana Torres", 1),
        ).fetchone()

    assert order is not None
    assert order["quantity"] == 2


def test_staff_can_open_kitchen(client):
    login(client, "admin")

    response = client.get("/kitchen")

    assert response.status_code == 200
    assert b"Kitchen Order Board" in response.data


# EDGE CASE (mine): Spaces should not count as a valid customer name.
def test_blank_customer_name_rejected(client):
    login(client, "ana")
    response = client.post(
        "/order/new",
        data={"customer": "   ", "item": "1", "quantity": "1"},
        follow_redirects=False,
    )

    assert response.status_code == 200
    assert b"Customer name is required." in response.data

    with app.app_context():
        saved_order = db.get_db().execute(
            "SELECT 1 FROM orders WHERE customer_name = ''"
        ).fetchone()
    assert saved_order is None


# EDGE CASE (mine): Quantity zero should not create an order.
def test_zero_quantity_rejected(client):
    login(client, "ana")
    response = client.post(
        "/order/new",
        data={"customer": "Ana Torres", "item": "1", "quantity": "0"},
        follow_redirects=False,
    )

    assert response.status_code == 200
    assert b"Select a menu item and enter a valid quantity." in response.data

    with app.app_context():
        saved_order = db.get_db().execute(
            """
            SELECT 1
            FROM orders
            JOIN order_items ON order_items.order_id = orders.id
            WHERE orders.customer_name = ? AND order_items.menu_item_id = ?
            """,
            ("Ana Torres", 1),
        ).fetchone()
    assert saved_order is None


# EDGE CASE (mine): Customers must not access the staff kitchen board.
def test_customer_cannot_access_kitchen(client):
    login(client, "ana")
    response = client.get("/kitchen")
    assert response.status_code == 403


# EDGE CASE (mine): An order cannot move backward from ready to received.
def test_invalid_status_transition_rejected(client):
    login(client, "admin")
    response = client.post(
        "/orders/103/status",
        data={"status": "received"},
        follow_redirects=False,
    )

    assert response.status_code == 302
    assert response.headers["Location"] == "/kitchen"

    with app.app_context():
        status = db.get_db().execute(
            "SELECT status FROM orders WHERE id = 103"
        ).fetchone()["status"]
    assert status == "ready"


# BUG BASH #1: Customer names longer than 100 characters must be rejected.
def test_bugbash_customer_name_too_long_rejected(client):
    login(client, "ana")
    long_name = "A" * 101
    response = client.post(
        "/order/new",
        data={"customer": long_name, "item": "1", "quantity": "1"},
        follow_redirects=False,
    )

    assert response.status_code == 200
    assert b"Customer name must be 100 characters or fewer." in response.data

    with app.app_context():
        saved_order = db.get_db().execute(
            "SELECT 1 FROM orders WHERE customer_name = ?",
            (long_name,),
        ).fetchone()
    assert saved_order is None


# BUG BASH #2: An order quantity above 100 must be rejected.
def test_bugbash_quantity_limit_rejected(client):
    login(client, "ana")
    response = client.post(
        "/order/new",
        data={"customer": "Ana Torres", "item": "1", "quantity": "101"},
        follow_redirects=False,
    )

    assert response.status_code == 200
    assert b"Quantity cannot exceed 100." in response.data

    with app.app_context():
        saved_order = db.get_db().execute(
            """
            SELECT 1
            FROM orders
            JOIN order_items ON order_items.order_id = orders.id
            WHERE order_items.quantity = 101
            """,
        ).fetchone()
    assert saved_order is None


# BUG BASH #3: Reusing a submitted order token must not create another order.
def test_bugbash_duplicate_order_submission_rejected(client):
    login(client, "ana")

    with app.app_context():
        baseline_count = db.get_db().execute(
            """
            SELECT COUNT(*) AS count
            FROM orders
            WHERE customer_name = 'Ana Torres'
            """,
        ).fetchone()["count"]

    first = client.post(
        "/order/new",
        data={
            "customer": "Ana Torres",
            "item": "1",
            "quantity": "1",
            "order_token": "bugbash-duplicate-token",
        },
        follow_redirects=False,
    )
    second = client.post(
        "/order/new",
        data={
            "customer": "Ana Torres",
            "item": "1",
            "quantity": "1",
            "order_token": "bugbash-duplicate-token",
        },
        follow_redirects=False,
    )

    assert first.status_code == 302
    assert second.status_code == 302

    with app.app_context():
        saved_orders = db.get_db().execute(
            """
            SELECT COUNT(*) AS count
            FROM orders
            WHERE customer_name = 'Ana Torres'
            """,
        ).fetchone()["count"]
    assert saved_orders == baseline_count + 1


# BUG BASH #5: Menu item names longer than 100 characters must be rejected.
def test_bugbash_menu_item_name_too_long_rejected(client):
    login(client, "admin")
    long_name = "M" * 101
    response = client.post(
        "/admin/menu/new",
        data={
            "name": long_name,
            "category": "Food",
            "price": "3.00",
        },
        follow_redirects=False,
    )

    assert response.status_code == 200
    assert b"Menu item name must be 100 characters or fewer." in response.data

    with app.app_context():
        saved_item = db.get_db().execute(
            "SELECT 1 FROM menu_items WHERE name = ?",
            (long_name,),
        ).fetchone()
    assert saved_item is None


def test_legacy_database_migration_preserves_orders_and_rejects_duplicate_tokens(
    tmp_path,
):
    database_path = tmp_path / "legacy.sqlite"
    with sqlite3.connect(database_path) as connection:
        connection.execute(
            """
            CREATE TABLE orders (
                id INTEGER PRIMARY KEY,
                customer_name TEXT NOT NULL
            )
            """
        )
        connection.execute(
            "INSERT INTO orders (id, customer_name) VALUES (1, 'Existing order')"
        )

    db.migrate_order_submission_token(str(database_path))

    with sqlite3.connect(database_path) as connection:
        existing_order = connection.execute(
            "SELECT id, customer_name, submission_token FROM orders WHERE id = 1"
        ).fetchone()
        assert existing_order == (1, "Existing order", None)

        connection.execute(
            "INSERT INTO orders (customer_name, submission_token) VALUES (?, ?)",
            ("First order", "duplicate-check"),
        )
        with pytest.raises(sqlite3.IntegrityError):
            connection.execute(
                "INSERT INTO orders (customer_name, submission_token) VALUES (?, ?)",
                ("Duplicate order", "duplicate-check"),
            )
