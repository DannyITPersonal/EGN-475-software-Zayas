# Café Calle Ocho

A Flask prototype for browsing a Cuban café menu, placing pickup orders, and letting staff manage orders from a kitchen board.

## Live link

**Deployment status: not yet deployed.** Replace this placeholder with the public URL after deployment:

`https://<your-pythonanywhere-username>.pythonanywhere.com`

## Project option and target users

**Option A — Café order board.** The prototype is for café customers who want to browse menu items and submit an order, and café staff who need to manage the menu and move orders through preparation and pickup.

## Features

- Browse menu items by category and see prices.
- Register, log in, and place pickup orders as a customer.
- See a customer's own order history and current statuses.
- View all orders on the staff kitchen board and advance statuses from received to preparing, ready, and picked up.
- Add, edit, remove, and manage availability for menu items as staff.
- Store accounts, menu items, and orders in SQLite.

## Screenshots

These are existing local prototype screenshots, not evidence of a live PythonAnywhere deployment.

### Menu
![Café menu grouped by category](iteration_screenshots/w6a2_prep/menu.png)

### Placing an order
![Customer order form](iteration_screenshots/w6a2_prep/place_order.png)

### Kitchen board and order status controls
![Staff kitchen board](iteration_screenshots/w6a2_prep/kitchen_board.png)

### Menu administration
![Staff menu administration](iteration_screenshots/w6a2_prep/menu_admin.png)

## Run locally

From PowerShell on Windows:

```powershell
git clone https://github.com/DannyITPersonal/EGN-475-software-Zayas.git
cd EGN-475-software-Zayas
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
$env:SECRET_KEY = "local-development-only"
flask --app app init-db
flask --app app run --debug
```

Open `http://127.0.0.1:5000`. `init-db` creates the SQLite database under Flask's `instance` directory and loads the sample menu and orders. The schema drops existing tables, so run it only against an empty database or when you intend to reset all saved data. Do not reuse the example local secret or demo passwords outside testing.

On startup, the app safely adds the order-submission token column and uniqueness index to an existing database if they are missing; existing orders are preserved.

## Demo accounts (testing only)

| Role | Username | Password |
|---|---|---|
| Customer | `test-customer` | `Customer12345` |
| Staff | `admin` | `Admin12345` |

These accounts are created by `flask --app app init-db`; they are for a classroom prototype only. Do not use these credentials for any personal account. Replace or disable known demo credentials before using the app for real customers.

## PythonAnywhere deployment

Deployment is not complete yet; there is no verified live URL or server error log to report. Once a PythonAnywhere account is available:

1. Clone this public repository in a Bash console and create a virtualenv using the Python version selected for the web app.
2. Install `requirements.txt` in that virtualenv.
3. Add a **Manual configuration** web app, then set its source directory and virtualenv.
4. In the server-only WSGI file, add the repository path to `sys.path`, set `os.environ["SECRET_KEY"]` to a newly generated random secret, and import `app` as `application`. Do not put the real secret in this repository.
5. Run `flask --app app init-db` from the repository with the virtualenv active, then reload the web app.
6. Use the PythonAnywhere error log to investigate any failures; test customer and staff workflows from desktop and phone, and have an outside tester complete the main task.

The templates currently load Pico CSS from jsDelivr and do not include local static assets, so a `/static/` mapping is not currently needed. Add one if local static files are introduced.

## How Copilot was used

Copilot assisted with earlier mockups, user-story review, schema and test work documented in [AI_USAGE_LOG.md](AI_USAGE_LOG.md). For this deployment-preparation task it reviewed the Flask configuration and existing repository evidence, added a test-only customer demo account, verified it with the test suite, and prepared this README and the accompanying submission document. It did not access a PythonAnywhere account, publish the app, or perform phone or outside-user testing.

## Known limitations and next steps

- The public deployment, phone testing, outside-user test, deployment error log, and live-site evidence are still outstanding.
- Demo credentials are intentionally predictable test credentials and must not be used for real accounts.
- Orders are pickup workflow records; the prototype does not process payments.
- SQLite and this single-instance prototype are for learning and demonstration, not production-scale service.
- After deployment, add the verified live link, capture at least four live workflow screenshots, complete role-based and phone testing, record the real deployment errors and fixes, and add the required evidence to the submission document.
