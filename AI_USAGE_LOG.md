# AI Usage Log

**Project:** Café Calle Ocho Ordering Application
**Date:** November 3, 2026  
**AI tool:** AI assistant using Copilot SDK in VS Code

## Purpose of AI assistance

AI assistance was used to review the supplied user stories against INVEST and to create static HTML mockups for the café ordering application. Requirements and sample data were supplied by the project owner.

## Work completed

| Activity | AI assistance provided |
|---|---|
| User story review | Identified potential size, ambiguity, and testability concerns in the supplied stories. The review was recorded in `USER_STORY_REVIEW.md`. |
| Customer menu mockup | Created `mockup/menu.html` with the requested navigation, menu categories, sample items and prices, and a link to the order page. |
| Order mockup | Created `mockup/order.html` with a sample order table, quantities, prices, total, and links to continue shopping or view confirmation. |
| Confirmation mockup | Created `mockup/confirmation.html` with a sample order number, order details, total, received status, and navigation links. |
| Order history mockup | Created `mockup/history.html` with an order-number form, sample order and status, and an example not-found message. |
| Kitchen board mockup | Created `mockup/kitchen.html` with three sample orders and status controls. |
| Menu administration mockup | Created `mockup/menu-admin.html` with a sample item table, an add-item form, and edit/save/cancel controls. |

## Requirements followed

- Used semantic HTML and the requested Pico CSS 2 stylesheet from jsDelivr.
- Used static sample data.
- Added no JavaScript, backend, or database functionality.
- Implemented the layouts from the written requirements; no separate wireframe files were provided in the reviewed materials.

## Verification performed

- Opened the menu, order, confirmation, history, kitchen, and menu administration pages in a browser and checked their rendered content.
- Followed the menu's **View Order** link to the order page.
- Followed the order page's **Place Order** link to the confirmation page.
- Followed the confirmation page's **Check Order Status** link to the history page.
- Ran `git diff --check` after the mockup changes.

## Limitations and review

The pages are visual prototypes. Add, remove, search, save, edit, cancel, and order-status controls do not update data or perform real operations. The order search and not-found message are illustrative only. Sample content and the resulting layouts should be reviewed and adjusted by the project owner before submission or implementation.

## Additional AI assistance — November 10, 2026

| Activity | AI assistance provided | Verification |
|---|---|---|
| Menu Jinja template | Updated `templates/menu.html` to extend `base.html`, display menu items grouped by category, format prices to two decimal places, and use `url_for()` for item and order links. | Requested `/menu` and checked item names, formatted prices, and generated links. |
| Kitchen Jinja template | Updated `templates/kitchen.html` to extend `base.html` and display each order in its own card, preserving the wireframe's order details and display-only status controls. | Requested `/kitchen` and checked all three sample orders and their customer, items, time, and status. Used bracket access for the `items` dictionary key to avoid Jinja resolving the dictionary method. |
| Menu detail route review | Reviewed the route's integer URL converter, in-memory item lookup by ID, and `abort(404)` behavior. No code change or database functionality was needed. | Confirmed an existing item returns 200, while an unknown ID and a non-integer path return 404. |

## Week 4 — SQLite database schema — November 17, 2026

**Project option:** Option A — Cuban café ordering system

AI assistance was used to create `schema.sql` for the Café Calle Ocho Flask project based on the project owner's requested tables and constraints.

| Activity | AI assistance provided | Verification |
|---|---|---|
| Database schema | Created `users`, `menu_items`, `orders`, and `order_items` tables. Added auto-incrementing integer primary keys, foreign-key references, SQLite-compatible defaults, integer prices in cents, boolean-style availability values, the `received` order-status default, and a default quantity of 1. Added drop statements in dependency order so the schema can rebuild the database. | Executed the script twice with SQLite; verified the sample data, requested defaults, and foreign-key integrity. |
| Sample data | Added six realistic Café Calle Ocho menu items and three guest sample orders, with order-item rows linking each order to menu items. | Confirmed the seeded menu, orders, and order items were present after execution. |

## Week 4 — Assignment 2: User-Testing Feedback — November 17, 2026

**Project:** Café Calle Ocho Ordering Application
**Project option:** Option A — Cuban café ordering system

AI assistance was used to organize the supplied user-testing results and prepare submission-ready feedback decisions and GitHub issue descriptions.

| Activity | AI assistance provided | Verification |
|---|---|---|
| Feedback organization | Organized the results from two testers for price lookup, category browsing, menu-item submission, and kitchen-board use. | Checked the decisions against the observed tester feedback and only applied fixes for reported confusion. |
| Priority decisions | Separated requested changes into fix next week, fix later, and not a problem. | Confirmed that the sandwich price was reported as easy to find by both testers and that category and save-confirmation concerns were reported by multiple testers. |
| GitHub issue preparation | Prepared issue titles and descriptions for category visibility and post-save confirmation. | Confirmed that the issue text requests the `feedback` label but no issue links were fabricated; the project owner must create them in the own GitHub repository. |

### Feedback decisions

| Feedback or issue | Decision | Reason |
|---|---|---|
| Menu category headings are not easy to notice. | Fix next week | Both testers needed extra time to locate or confirm the Drinks section. Clearer category separation should improve browsing. |
| The result of saving a new menu item is not obvious. | Fix next week | A clear success message or redirect would reassure staff that the item was saved. |
| Add photos or more detailed descriptions to menu items. | Fix later | This could improve the menu, but the basic browsing and menu-management tasks are more important for the next version. |
| The Cuban sandwich price was easy to find. | Not a problem | Both testers found the price without help, so no change is needed based on this test. |

### Prepared GitHub issues

**Issue 1 title:** Make menu categories easier to identify

**Issue 1 description:** During user testing, the Drinks category was not immediately noticeable. Improve the visual separation of menu categories so customers can scan the menu more easily. Add the feedback label.

**Issue 1 URL:** Not created yet

**Issue 2 title:** Show a clear confirmation after adding a menu item

**Issue 2 description:** After staff submit the menu item form, show a clear success message or redirect that confirms the item was saved. This should make the result of the action easier to understand. Add the feedback label.

**Issue 2 URL:** Not created yet

## Flask Menu and Order Workflow Assignment — November 24, 2026

**Project:** Café Calle Ocho Ordering Application
**AI tool:** AI assistant using Copilot SDK in VS Code

AI assistance was used to implement and test the menu-management and kitchen-order workflows in the Flask application.

| Activity | AI assistance provided | Verification |
|---|---|---|
| Menu item editing and validation | Added an edit route and reusable `validate_item` function for required names, safe price conversion and limits, database-backed categories, and duplicate names ignoring case and extra spaces. | Exercised valid and invalid create/edit submissions with a temporary SQLite database; confirmed error messages and entered values were preserved. |
| Menu item deletion | Added a POST-only delete route with parameterized SQL. Items referenced by orders are marked unavailable rather than removed, preserving order records. | Confirmed GET is rejected, missing items return 404, unreferenced items are deleted, and referenced items remain available to existing orders. |
| Order status workflow | Added `NEXT_STATUS` and a POST-only status route for `received` → `preparing` → `ready` → `picked up`. | Tested valid and invalid transitions, including rejection after `picked up`, and verified database status values. |
| Kitchen board | Connected the board to SQLite and added status badges and POST buttons for only the next allowed transition. | Verified the kitchen route renders and each order has the appropriate next-step control. |
| Flash messages | Added shared flash display to `base.html`, so messages appear on pages extending it and are consumed after display. | Confirmed a message appeared once and was absent on the next page load. |
| Menu administration | Added `/admin/menu` with an item table and add, edit, and delete actions. Moved management controls off the customer-facing menu and redirected completed management actions to the admin page. | Tested the admin page and CRUD redirects; confirmed `/admin/menu` returned HTTP 200. |

### Assignment questions

1. **Why redirect after a successful form?**
   Redirecting after a successful POST follows Post/Redirect/Get: Flask saves the submission, then sends the browser to a page loaded with GET. This helps prevent a refresh from repeating the POST. In Interactive 5A, the missing redirect allowed a refresh to repeat the previous form submission, potentially saving the same information again.

2. **Why must delete use POST?**
   Deletion changes database state, so it should not be triggered by a GET request intended for retrieving a page. A browser prefetch, crawler, or other automated service could follow a GET delete link unintentionally. The delete form submits by POST, and the route accepts only POST.

3. **Which additional validation rule was added?**
   Menu item names are checked for duplicates after normalizing capitalization and extra whitespace. This helps prevent staff from adding the same item under slightly different spellings or spacing.

4. **What AI-assisted code was changed, and why?**
   The customer-facing menu originally contained Add, Edit, and Delete controls. Those administrative actions were moved to a dedicated menu-admin page because they did not belong on the customer menu. The delete action uses a POST form rather than a normal link.

## Week 5 — Assignment 5A2: Iterating from User Feedback — November 24, 2026

**Project:** Café Calle Ocho Ordering Application

**AI tool:** AI assistant using Copilot SDK in VS Code

AI assistance was requested to implement feedback-based improvements from the supplied Week 5 assignment guide. The changes below are based on the recorded observations from testers Alex and Maria; no feedback was invented.

| Feedback from testing | AI assistance provided | Verification |
|---|---|---|
| Alex found the Drinks heading after 45 seconds and said it could stand out more. Maria found it after 55 seconds and paused to check whether all drinks were listed. Both testers found the Cuban sandwich price (Alex: 25 seconds; Maria: 35 seconds). | Added category jump buttons and more noticeable category headings to `templates/menu.html`. Kept the sandwich price display unchanged because both testers found it without help. | Clicked the Food category button and confirmed navigation to `#menu-category-2`. |
| Alex saved a pastry in 55 seconds but asked whether the save worked. Maria completed the task in 1 minute 10 seconds and hesitated because the next step was unclear. | Added a success flash message after a menu item is created in `app.py`. | Submitted the form using an isolated database and confirmed the success message appeared after redirect. Verified the project database was unchanged. |
| Alex identified the Ready order on the kitchen board in 35 seconds and said order status should be easy to understand. Maria identified it in 30 seconds using the status label. | Added color-coded status badges and a brief status guide to `templates/kitchen.html`. | Checked the status guide and badges, and tested transition buttons using a temporary database initialized with active statuses. |

### Changes and evidence

The improvements were committed separately:

- `61f07a1` — `Iteration: improve menu category scanning (feedback #1-#3)`
- `146a751` — `Iteration: confirm menu item saves (feedback #4-#5)`
- `9cf3e03` — `Iteration: clarify order status (feedback #6-#7)`

Before-and-after screenshots are saved in `iteration_screenshots/feedback_1_categories/`, `iteration_screenshots/feedback_2_save_confirmation/`, and `iteration_screenshots/feedback_3_order_status/`.

### Verification and limitations

Confirmed the category jump link works, the save confirmation appears after a successful submission, and the kitchen board displays the status guide, badges, and appropriate next-status controls. The relevant application pages returned HTTP 200, and `git diff --check` passed. A complete customer order-submission flow was not verified as part of these feedback-driven changes.

## Authentication and Role-Based Access Assignment — December 1, 2026

**Project:** Café Calle Ocho Ordering Application

**AI tool:** AI assistant using Copilot SDK in VS Code

AI assistance was used to implement user accounts, authentication, role-based page protection, navigation changes, customer order ownership, and a custom 404 page for the supplied Flask assignment guide.

| Activity | AI assistance provided | Verification |
|---|---|---|
| Database users table | Updated `schema.sql` to add a `users` table with an auto-incrementing ID, unique username, password hash, and a role constraint limited to `customer` or `staff`. | Reinitialized the SQLite database and confirmed the `users` table and constraints. |
| Order ownership | Added `user_id` to the `orders` table as a foreign key reference to `users(id)`. | Reinitialized the database and verified the updated table schema. |
| Staff initialization | Updated `db.py` to create the staff account `admin` with the supplied development password, hashed using `generate_password_hash()`, and only when that username does not already exist. | Ran `flask init-db` successfully and verified the staff login. |
| Secret key | Confirmed `app.py` configures `SECRET_KEY` from the `SECRET_KEY` environment variable with the development fallback `dev`. | The application started and Flask session tests completed successfully. |
| Registration | Added `/register` with GET and POST support, username and password validation, password hashing, parameterized SQL, customer-role assignment, duplicate-username handling, and flash messages. | Registered a temporary test customer, confirmed login, and removed the test account from the database afterward. |
| Login and logout | Added `/login` and POST-only `/logout` routes. Login clears the session, stores `session["user_id"]`, verifies the password hash, and redirects to the home page. | Tested successful staff and customer login and logout behavior. |
| Logged-in user loading | Added `load_logged_in_user()` to retrieve the current user into `g.user` on every request. | Confirmed guest, customer, and staff views receive the correct session state. |
| Access decorators | Added `login_required` and `staff_required`, and applied them to staff and protected routes. | Guest staff-page requests redirected to login; customer requests returned 403; staff requests returned 200. |
| Customer order protection | Restricted `/orders` to the logged-in user's `user_id` for customer accounts and included `g.user["id"]` when creating customer orders. | Verified customer staff-page restrictions and the database ownership field in the order creation flow. |
| Navigation | Updated `base.html` to show Login and Register to guests, My Orders and logout to customers, and the Kitchen Board and Menu Admin to staff. | Reviewed the role-specific navigation and exercised the related routes. |
| 404 page | Added `404.html` and a custom Flask 404 error handler. | Requested an unknown route and confirmed an HTTP 404 response rendered the custom page. |
| Application startup | Started `app.py` and verified that the Flask development server responded successfully. | Confirmed `http://127.0.0.1:5000/` returned HTTP 200. |

### Assignment credentials used for development verification

The development staff account created by the database initialization was:

- Username: `admin`
- Password: `Admin12345`

The password is stored as a Werkzeug password hash and is not stored in the database as plain text.

### Verification and limitations

The database initialization, staff login, temporary customer registration and login, guest redirects, staff route access, customer 403 restrictions, custom 404 route, and application startup were tested. The temporary customer account was deleted after testing. A real production secret key was not created or committed; the assignment's development fallback remains in use.

### Access Test Results

Tests were run with Flask's test client using a temporary SQLite database and test sessions for guest, customer, and staff. The temporary test database was removed afterward; the project database was not changed.

| Page | Guest – expected result | Customer – expected result | Staff – expected result | Actual result / notes |
|---|---|---|---|---|
| Home | Opens | Opens | Opens | Passed: guest 200, customer 200, staff 200. |
| My Orders | Redirect to login | Only own orders | Own orders or all (explain) | Passed: guest redirected to `/login` (302); customer saw their own order (201) and not another customer's order (202); staff saw orders belonging to both customers (all orders). |
| Kitchen Board | Redirect to login | 403 Forbidden | Opens | Passed: guest redirected to `/login` (302); customer received 403; staff opened the page (200). |
| Menu Admin | Redirect to login | 403 Forbidden | Opens | Passed: guest redirected to `/login` (302); customer received 403; staff opened the page (200). |
| `/does-not-exist` | Custom 404 | Custom 404 | Custom 404 | Passed: all roles received HTTP 404 and the custom page displayed “Page Not Found.” |

**Result:** All actual results matched the expected access behavior. The order-visibility check used separate test customers to verify that customer orders are private while staff can view all customers' orders.

### Application Features and Implementation Notes

| Feature | What the application should do | Implementation evidence / notes |
|---|---|---|
| Users table | Store username, password_hash, and role (customer or staff). | `schema.sql` defines `users` with an auto-incrementing `id`, unique and required `username`, required `password_hash`, and a required `role` constrained to `customer` or `staff`. The `orders.user_id` column references `users(id)`. |
| Password security | Use `generate_password_hash()` when registering and `check_password_hash()` when logging in. | `/register` stores `generate_password_hash(password)` instead of the plain-text password. `/login` verifies credentials with `check_password_hash(user["password_hash"], password)` and uses the same error message for an unknown username and an incorrect password. |
| Registration | Validate username and password; handle duplicate usernames without crashing. | `app.py` provides GET/POST `/register`; it rejects an empty username and passwords shorter than eight characters, assigns new accounts the `customer` role, uses parameterized SQL, catches `sqlite3.IntegrityError`, and flashes “That username is taken.” `templates/register.html` provides the registration form. |
| Login and logout | Use Flask session; clear session on login and logout. | GET/POST `/login` clears the session and stores the authenticated account ID in `session["user_id"]`. POST-only `/logout` clears the session. Forms are in `templates/login.html`, and the navigation logout form submits by POST. |
| Current user | Load the signed-in account into `g.user` before each request. | The `@app.before_request` function `load_logged_in_user()` reads `session["user_id"]`; it sets `g.user` to `None` for a guest or loads that user's database row with a parameterized query. |
| Route protection | Redirect guests to login; return 403 for customers who open staff pages. | `login_required` redirects unauthenticated users to `/login`; `staff_required` aborts with 403 unless the authenticated user has the staff role. Protected customer route: `/order/new`. Protected customer-order route: `/orders`. Staff-only routes/actions: `/kitchen`, `/admin/menu`, `/admin/menu/new`, `/items/<item_id>/edit`, `/items/<item_id>/delete`, and `/orders/<order_id>/status`. |
| Order ownership | Customers see only orders whose user_id matches their own user ID. | Customer order history filters with `WHERE orders.user_id = ?` using `g.user["id"]`. Staff order history omits that filter and displays all orders. The `/order/new` POST inserts `g.user["id"]` into `orders.user_id` and then inserts the selected item into `order_items`. |
| Navigation | Show links based on whether the visitor is logged in and their role. | `templates/base.html` always shows Home and Menu; guests see Login and Register; customers see Place Order and My Orders; staff see Kitchen Board and Menu Admin; authenticated users get a POST logout form. |
| Pico CSS | Apply Pico CSS consistently through base.html. | `templates/base.html` loads Pico CSS 2 from jsDelivr in the shared `<head>` and wraps the flash messages and page content block in `<main class="container">`. |
| Custom 404 | Display a custom page and return HTTP status 404. | `app.py` registers `page_not_found` with `@app.errorhandler(404)` and returns `render_template("404.html"), 404`. `templates/404.html` displays “Page Not Found” and links to the home endpoint. Tests confirmed the custom page and 404 status for guests, customers, and staff. |

### AI Assistance Record

| Record | Details |
|---|---|
| Assignment input | The project owner supplied the authentication assignment instructions and requested that the existing Café Calle Ocho Flask application be updated to meet them. |
| AI assistance | The AI assistant using Copilot SDK in VS Code inspected the existing application, implemented the authentication and role-based access changes, created the required templates, and documented the work in this log. |
| Review and validation | The implementation was checked against the assignment requirements. Flask test-client checks covered registration/login, guest/customer/staff route access, private customer orders, staff access to all orders, and the custom 404 response. Checks used an isolated temporary database. |
| AI-generated documentation | Added the Access Test Results table with observed responses and the Application Features and Implementation Notes table describing relevant schema, route, and template evidence. |
| Limitations | The development staff credential is for local assignment testing only. The project still uses the specified development secret-key fallback unless `SECRET_KEY` is set in the environment. |

### Additional assignment work — December 1, 2026

| Activity | AI assistance provided | Verification |
|---|---|---|
| Authentication regression tests | Added `tests/test_auth_access.py` to check registration validation and password hashing, duplicate usernames, login errors, POST-only logout, guest/customer/staff route permissions, customer order privacy, staff visibility of all orders, staff-only POST restrictions, and custom 404 behavior. | Ran `.\venv\Scripts\python.exe -m unittest discover -s tests -v`; all 8 tests passed. Tests use an isolated temporary SQLite database. |
| Setup and testing guide | Added `AUTHENTICATION_TESTING.md` with local initialization and run commands, development-account caveat, role access summary, and the test command. | Confirmed commands and documented routes match the implemented Flask application. |
