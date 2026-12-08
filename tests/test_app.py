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
