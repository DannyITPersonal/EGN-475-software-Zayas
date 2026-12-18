
import os
import sqlite3
import click

from flask import current_app, g
from werkzeug.security import generate_password_hash


def migrate_order_submission_token(database_path):
    if not os.path.isfile(database_path):
        return

    connection = sqlite3.connect(database_path)
    try:
        with connection:
            orders_table = connection.execute(
                "SELECT 1 FROM sqlite_master WHERE type = 'table' AND name = 'orders'"
            ).fetchone()
            if orders_table is None:
                return

            columns = {
                row[1] for row in connection.execute("PRAGMA table_info(orders)")
            }
            if "submission_token" not in columns:
                connection.execute(
                    "ALTER TABLE orders ADD COLUMN submission_token TEXT"
                )
                connection.execute(
                    """
                    CREATE UNIQUE INDEX idx_orders_submission_token
                    ON orders (submission_token)
                    """
                )
    finally:
        connection.close()


def get_db():
    if "db" not in g:
        g.db = sqlite3.connect(
            current_app.config["DATABASE"]
        )

        # Make database rows behave like dictionaries
        g.db.row_factory = sqlite3.Row

        # Enable foreign key enforcement
        g.db.execute("PRAGMA foreign_keys = ON")

    return g.db


def close_db(e=None):
    db = g.pop("db", None)

    if db is not None:
        db.close()


def init_db():
    db = get_db()

    with current_app.open_resource("schema.sql") as f:
        db.executescript(f.read().decode("utf8"))

    db.execute(
        """
        INSERT INTO users (username, password_hash, role)
        SELECT ?, ?, ?
        WHERE NOT EXISTS (SELECT 1 FROM users WHERE username = ?)
        """,
        (
            "admin",
            generate_password_hash("Admin12345"),
            "staff",
            "admin",
        ),
    )
    db.execute(
        """
        INSERT INTO users (username, password_hash, role)
        SELECT ?, ?, ?
        WHERE NOT EXISTS (SELECT 1 FROM users WHERE username = ?)
        """,
        (
            "test-customer",
            generate_password_hash("Customer12345"),
            "customer",
            "test-customer",
        ),
    )
    db.commit()


@click.command("init-db")
def init_db_command():
    init_db()
    click.echo("Initialized the database.")


def init_app(app):
    migrate_order_submission_token(app.config["DATABASE"])
    app.teardown_appcontext(close_db)
    app.cli.add_command(init_db_command)
