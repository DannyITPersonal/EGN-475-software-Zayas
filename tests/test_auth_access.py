import os
import tempfile
import unittest

from werkzeug.security import check_password_hash, generate_password_hash

from app import app
import db


class AuthenticationAccessTests(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.original_database = app.config["DATABASE"]
        app.config.update(
            TESTING=True,
            DATABASE=os.path.join(self.temp_dir.name, "test.sqlite"),
        )
        with app.app_context():
            db.init_db()
            database = db.get_db()
            database.execute(
                "INSERT INTO users (username, password_hash, role) VALUES (?, ?, ?)",
                ("customer-one", generate_password_hash("Customer123"), "customer"),
            )
            database.execute(
                "INSERT INTO users (username, password_hash, role) VALUES (?, ?, ?)",
                ("customer-two", generate_password_hash("Customer123"), "customer"),
            )
            customer_one = database.execute(
                "SELECT id FROM users WHERE username = ?",
                ("customer-one",),
            ).fetchone()["id"]
            customer_two = database.execute(
                "SELECT id FROM users WHERE username = ?",
                ("customer-two",),
            ).fetchone()["id"]
            database.execute(
                """
                INSERT INTO orders (user_id, customer_name, status)
                VALUES (?, ?, ?)
                """,
                (customer_one, "Customer One", "received"),
            )
            database.execute(
                """
                INSERT INTO orders (user_id, customer_name, status)
                VALUES (?, ?, ?)
                """,
                (customer_two, "Customer Two", "received"),
            )
            database.commit()

        self.guest = app.test_client()
        self.customer = app.test_client()
        self.login(self.customer, "customer-one", "Customer123")
        self.staff = app.test_client()
        self.login(self.staff, "admin", "Admin12345")

    def tearDown(self):
        app.config["DATABASE"] = self.original_database
        self.temp_dir.cleanup()

    @staticmethod
    def login(client, username, password):
        return client.post(
            "/login",
            data={"username": username, "password": password},
            follow_redirects=False,
        )

    def test_registration_hashes_password_and_assigns_customer_role(self):
        response = self.guest.post(
            "/register",
            data={"username": "new-customer", "password": "NewCustomer123"},
        )
        self.assertEqual(response.status_code, 302)
        self.assertEqual(response.headers["Location"], "/login")

        with app.app_context():
            user = db.get_db().execute(
                "SELECT password_hash, role FROM users WHERE username = ?",
                ("new-customer",),
            ).fetchone()
        self.assertTrue(check_password_hash(user["password_hash"], "NewCustomer123"))
        self.assertEqual(user["role"], "customer")

    def test_demo_customer_account_is_seeded_for_local_testing(self):
        response = self.guest.post(
            "/login",
            data={"username": "test-customer", "password": "Customer12345"},
        )

        self.assertEqual(response.status_code, 302)
        self.assertEqual(self.guest.get("/orders").status_code, 200)
        self.assertEqual(self.guest.get("/kitchen").status_code, 403)

    def test_registration_rejects_invalid_and_duplicate_accounts(self):
        missing_username = self.guest.post(
            "/register",
            data={"username": " ", "password": "Customer123"},
        )
        short_password = self.guest.post(
            "/register",
            data={"username": "short-password", "password": "short"},
        )
        duplicate_username = self.guest.post(
            "/register",
            data={"username": "customer-one", "password": "Customer123"},
        )

        self.assertEqual(missing_username.status_code, 200)
        self.assertIn(b"Username is required.", missing_username.data)
        self.assertEqual(short_password.status_code, 200)
        self.assertIn(b"Password must be at least 8 characters.", short_password.data)
        self.assertEqual(duplicate_username.status_code, 200)
        self.assertIn(b"That username is taken", duplicate_username.data)

    def test_bugbash_registration_username_too_long_rejected(self):
        long_username = "U" * 101
        response = self.guest.post(
            "/register",
            data={"username": long_username, "password": "Customer123"},
        )

        self.assertEqual(response.status_code, 200)
        self.assertIn(
            b"Username must be 100 characters or fewer.",
            response.data,
        )
        with app.app_context():
            saved_user = db.get_db().execute(
                "SELECT 1 FROM users WHERE username = ?",
                (long_username,),
            ).fetchone()
        self.assertIsNone(saved_user)

    def test_login_uses_same_message_for_invalid_credentials(self):
        unknown_user = self.guest.post(
            "/login",
            data={"username": "not-a-user", "password": "WrongPassword"},
        )
        wrong_password = self.guest.post(
            "/login",
            data={"username": "customer-one", "password": "WrongPassword"},
        )

        self.assertEqual(unknown_user.status_code, 200)
        self.assertEqual(wrong_password.status_code, 200)
        self.assertIn(b"Incorrect username or password.", unknown_user.data)
        self.assertIn(b"Incorrect username or password.", wrong_password.data)

    def test_logout_requires_post_and_clears_session(self):
        get_response = self.customer.get("/logout")
        post_response = self.customer.post("/logout")

        self.assertEqual(get_response.status_code, 405)
        self.assertEqual(post_response.status_code, 302)
        with self.customer.session_transaction() as session:
            self.assertNotIn("user_id", session)

    def test_guest_customer_and_staff_route_access(self):
        self.assertEqual(self.guest.get("/").status_code, 200)
        self.assertEqual(self.customer.get("/").status_code, 200)
        self.assertEqual(self.staff.get("/").status_code, 200)

        self.assertEqual(self.guest.get("/orders").status_code, 302)
        self.assertEqual(self.guest.get("/kitchen").status_code, 302)
        self.assertEqual(self.guest.get("/admin/menu").status_code, 302)
        self.assertEqual(self.customer.get("/orders").status_code, 200)
        self.assertEqual(self.customer.get("/kitchen").status_code, 403)
        self.assertEqual(self.customer.get("/admin/menu").status_code, 403)
        self.assertEqual(self.staff.get("/orders").status_code, 200)
        self.assertEqual(self.staff.get("/kitchen").status_code, 200)
        self.assertEqual(self.staff.get("/admin/menu").status_code, 200)

    def test_customer_sees_only_own_orders_and_staff_sees_all(self):
        customer_orders = self.customer.get("/orders").get_data(as_text=True)
        staff_orders = self.staff.get("/orders").get_data(as_text=True)

        self.assertIn("Customer One", customer_orders)
        self.assertNotIn("Customer Two", customer_orders)
        self.assertIn("Customer One", staff_orders)
        self.assertIn("Customer Two", staff_orders)

    def test_custom_404_is_returned_for_each_role(self):
        for client in (self.guest, self.customer, self.staff):
            with self.subTest(client=client):
                response = client.get("/does-not-exist")
                self.assertEqual(response.status_code, 404)
                self.assertIn(b"Page Not Found", response.data)

    def test_staff_only_post_action_rejects_guest_and_customer(self):
        guest_response = self.guest.post(
            "/orders/101/status",
            data={"status": "preparing"},
        )
        customer_response = self.customer.post(
            "/orders/101/status",
            data={"status": "preparing"},
        )

        self.assertEqual(guest_response.status_code, 302)
        self.assertEqual(customer_response.status_code, 403)


if __name__ == "__main__":
    unittest.main()
