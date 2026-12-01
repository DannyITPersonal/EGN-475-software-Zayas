# Authentication and Access Control

This guide covers the account and role-based access features for the Café Calle Ocho Flask application.

## Initialize and run the application

From the project directory, initialize the local database and start the Flask development server:

```powershell
.\venv\Scripts\python.exe -m flask --app app init-db
.\venv\Scripts\python.exe app.py
```

Open `http://127.0.0.1:5000/` in a browser. Database initialization recreates tables from `schema.sql`; back up any data you need before running `init-db`.

The initialization command creates the local staff account `admin` with password `Admin12345` if it does not already exist. This is a development-only credential; do not use it in a deployed application.

Customers can create an account at `/register` and sign in at `/login`. Registration requires a non-empty username and a password of at least eight characters.

## Access rules

| Page or action | Guest | Customer | Staff |
|---|---|---|---|
| Home and menu | Allowed | Allowed | Allowed |
| Place an order | Redirected to login | Allowed | Allowed |
| My Orders | Redirected to login | Own orders only | All orders |
| Kitchen Board | Redirected to login | 403 Forbidden | Allowed |
| Menu Admin and item changes | Redirected to login | 403 Forbidden | Allowed |
| Logout | Not applicable | POST only | POST only |

Unknown pages display the custom 404 template and retain the HTTP 404 status.

## Run automated access tests

The project dependencies include Flask and Werkzeug. Run the authentication, registration, order-ownership, route-access, and custom 404 regression tests with:

```powershell
.\venv\Scripts\python.exe -m unittest discover -s tests -v
```

The tests initialize a separate temporary SQLite database and remove it when finished; they do not reset the application's `instance/cafe.sqlite` database.
