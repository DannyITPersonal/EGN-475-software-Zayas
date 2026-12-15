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

## Week 6 Assignment 2 — Usability Test Preparation — December 8, 2026

**Project:** Café Calle Ocho Ordering Application

**AI tool:** AI assistant using Copilot SDK in VS Code

AI assistance was used to organize the Week 6 usability-test setup and to add automated edge-case coverage for the current Flask application.

| Activity | AI assistance provided | Verification |
|---|---|---|
| Usability test worksheet | Prepared `W6A2_USABILITY_TEST_WORKSHEET.md` with an introduction, four task scripts, success criteria, test-result tables, findings sections, fix-selection sections, a final summary prompt, and an AI-log section. | Confirmed that the worksheet asks for observed results rather than invented findings and includes the final PDF checklist. |
| Dedicated test setup | Prepared a separate test-database workflow using `instance/w6a2_test.sqlite` rather than the regular `instance/cafe.sqlite` database. Documented the test accounts, order setup, reset command, and account/password separation. | Confirmed the worksheet contains the dedicated database path and reset instructions for preserving the oldest order and pastelito price between participants. |
| Prepared test data | Documented the prepared test accounts and Task 1-4 setup: `testcustomer`, `teststaff`, oldest order #104, other order #105, Cortadito, and Guava Pastelito at $3.00. | Confirmed the values match the application workflow and assignment task scripts. |
| Application screenshots | Kept and linked the prepared guest, menu, registration, order, customer-order, kitchen-board, menu-admin, and pastelito-edit screenshots in `iteration_screenshots/w6a2_prep/`. | Verified the screenshot paths are present and labeled as setup evidence, not participant findings. |
| Edge-case tests | Added pytest coverage to `tests/test_app.py` for blank customer names, zero quantities, customer access to the kitchen board, and rejection of a backward order-status transition. | Verified blank names and zero quantities do not create orders, customer kitchen access is denied, and a ready order cannot return to received. |

### Tester 1 record in the project worksheet

The project worksheet currently records Tester 1 observations for the first test participant:

| Task | Recorded result | Recorded evidence |
|---|---|---|
| Task 1 — register and order two Cortaditos | Success | The participant registered `customer1`; the test database confirmed order #106 contained two Cortaditos with status `received`. |
| Task 2 — find the existing order status | Unverified | The participant opened My Orders and a 30-second time was reported, but the correct verbal status answer was not captured. |
| Task 3 — mark the oldest order ready | Failed | The participant did not submit Mark Ready; order #104 remained `preparing`. |
| Task 4 — change pastelito price to $1.75 | Failed | The reported price was $5.00, and the test database still showed Guava Pastelito at $3.00. |

The worksheet leaves Tester 2 and Tester 3 results, additional comments, findings, two selected fixes, before-and-after screenshots, and the final 100-150 word summary incomplete until actual participant observations are added.

### Automated verification

The project pytest suite was run on December 8, 2026 with the available system Python:

```text
16 passed, 3 subtests passed in 11.08s
```

This run covered the Flask application routes, test-client order flow, authentication behavior, registration and login behavior, staff/customer route access, customer order privacy, custom 404 behavior, and the edge cases in `tests/test_app.py`.

## Week 7 Assignment 1 — Automated Testing — December 8, 2026

**Project:** Café Calle Ocho Ordering Application

**AI tool:** AI assistant using Copilot SDK in VS Code

AI assistance was used to set up pytest support, review the Flask application routes and database structure, create reviewed test coverage, and document the work in this AI usage log.

### Part 1 — pytest setup

| Activity | Project evidence | Verification |
|---|---|---|
| pytest configuration | Created `pytest.ini` in the project root with `pythonpath = .` and `testpaths = tests`. | pytest discovers tests under `tests/` and imports the project application modules. |
| Test fixtures | Created `tests/conftest.py` with Flask application and test-client fixtures using a temporary SQLite database. | Tests do not use the real `instance/cafe.sqlite` database. |
| Test dependency | Updated `requirements.txt` to include pytest and the Flask project's runtime/test dependencies. | pytest 9.2.0 was available and the complete suite ran successfully. |
| Happy-path tests | Created `tests/test_app.py` for the home page, menu page, customer order placement and database save, customer order redirect, and staff kitchen access. | The project suite passed after test data and login roles were matched to the application. |
| Edge-case tests | Added four tests labeled `EDGE CASE (mine)` for blank customer names, quantity zero, customer access to the kitchen board, and a ready-to-received status rollback. | All four edge-case tests passed. |

The project currently has:

- `pytest.ini`
- `tests/conftest.py`
- `tests/test_app.py`
- `tests/test_auth_access.py`

The pytest setup and test files are present in the worktree. At the time of this log entry, they were not yet recorded in a Week 7 commit or verified as pushed to GitHub.

### Happy-path test coverage

| Test | What was checked | Result |
|---|---|---|
| `test_home_page` | `GET /` returns HTTP 200. | Passed |
| `test_menu_page` | `GET /menu` returns HTTP 200 and contains the Café Calle Ocho menu title. | Passed |
| `test_customer_can_place_order` | Customer login, order submission, redirect to `/orders`, and database insertion of quantity 2. | Passed |
| `test_staff_can_open_kitchen` | Staff login and access to the kitchen board. | Passed |

The order test does not rely only on the 302 redirect. It also queries `orders` and `order_items` in the temporary database to confirm that the submitted order and quantity were saved.

### Edge-case test coverage

| Test | Required behavior | Database or response check |
|---|---|---|
| `test_blank_customer_name_rejected` | Names containing only whitespace are invalid. | The route renders HTTP 200 with the validation message and no order with an empty customer name is saved. |
| `test_zero_quantity_rejected` | Quantity zero is invalid. | The route renders the validation message and no matching order-item row is saved. |
| `test_customer_cannot_access_kitchen` | A customer cannot open the staff kitchen board. | The test received HTTP 403. |
| `test_invalid_status_transition_rejected` | A ready order cannot move backward to `received`. | The route redirects to `/kitchen`, and order 103 remains in `ready` status. |

### Full test verification

The complete suite was run on December 8, 2026 with:

```powershell
python -m pytest -q
```

Actual project result:

```text
16 passed, 3 subtests passed in 11.08s
```

The run includes the happy-path tests, the four edge-case tests, authentication and role-access tests, and custom 404 behavior. It uses temporary test databases and did not verify that the committed project database was unchanged.

### Assignment questions

1. **Which edge-case test found a real bug?**

   None of the four required edge-case tests found a new application bug. Each behavior passed the existing implementation. The closest test was the whitespace-only customer-name case because it verifies that user input is normalized before validation; this specifically guards against spaces being accepted as a real name.

2. **Describe one test Copilot drafted that was wrong or useless and what changed.**

   Review of the drafted test patterns was required before they were kept. Tests had to match the application's actual `/login` route, `/order/new` route, customer and staff usernames, form field names (`customer`, `item`, `quantity`), and database query structure. A test that submits an order or checks staff access using an assumed route, role, or field name would be incorrect and must be corrected or rejected rather than accepted. The final tests log in as `ana` for customer actions and `admin` for staff actions, use the correct form fields, and check both redirects and database state.

3. **Why does a green suite not prove the app has no bugs?**

   An automated suite only verifies the situations and conditions represented by its tests. Other inputs, browser behavior, concurrency issues, missing edge cases, integration failures, and future code changes may still introduce bugs that the current tests do not exercise.

4. **What test would be written next with one more hour?**

   I would add a test verifying that a customer cannot modify or change another customer's order or view it through a direct order-history or order-detail route. This is relevant because customer order privacy is already enforced for the order-history page, and a follow-up test would help ensure the protection applies consistently to other order actions.

### Copilot usage and review

| Prompt used | What the AI produced or reviewed | Kept, changed, or rejected | Why |
|---|---|---|---|
| `Write pytest tests for the routes in app.py using tests/conftest.py and the login fixture.` | Draft happy-path test patterns for menu, customer orders, redirects, and staff access. | Changed | The tests were checked against the real routes and database structure; the final tests use `/menu`, `/order/new`, `/orders`, `/kitchen`, and the fields and roles actually implemented. |
| `Write a test for the menu page.` | A test checking that `/menu` returns HTTP 200. | Kept | It uses an existing route and checks the page response. |
| `Write a test for customer order creation and saving.` | A test for submitting an order and checking a redirect or result. | Changed | The final test logs in as the `ana` customer, uses `customer`, `item`, and `quantity`, follows the application redirect, and queries the temporary database to verify the saved quantity. |
| `Write a test for staff kitchen access.` | A test checking the kitchen route. | Changed | The test must login as the staff account `admin`; a customer login was not used because this page is staff-only. |
| `Write tests for blank names, zero quantity, wrong-role kitchen access, and invalid status rollback.` | Four edge-case test patterns and required `# EDGE CASE (mine):` comments. | Kept and adapted | The final tests match this application's actual form fields, status workflow, and database behavior; all four comments and tests are in `tests/test_app.py`. |

No other project-specific Copilot prompts or responses were invented or added to the log.

### Screenshot evidence

| Required screenshot | Evidence status | Project or verification evidence |
|---|---|---|
| VS Code project with activated virtual environment | Not saved as a separate file because desktop input blocked the screenshot workflow | VS Code showed the project Explorer and terminal panel during preparation. |
| pytest installed and version | Verified from the terminal | `python -m pytest --version` returned pytest 9.2.0. |
| VS Code Explorer with pytest files | Not saved as a separate file; project files were verified directly | `pytest.ini`, `requirements.txt`, `tests/conftest.py`, and `tests/test_app.py` exist in the workspace. |
| `tests/conftest.py` open | Source verified in the project | Temporary SQLite database fixtures are in `tests/conftest.py`. |
| First successful pytest test | Superseded by the complete verbose suite | The project suite was subsequently verified with all test names and the final summary visible. |
| Happy-path tests in `tests/test_app.py` | Source verified in the project | The file contains the menu, customer order, redirect/database-save, and staff kitchen tests. |
| Edge-case tests in `tests/test_app.py` | Source verified in the project | The file contains the four required `# EDGE CASE (mine):` tests. |
| Complete terminal test suite | Verified from terminal output; no separate image was saved | `python -m pytest -v` returned `16 passed, 3 subtests passed in 11.21s`. |
| GitHub repository contents | Saved after push | [w7a1_github_repository.png](./iteration_screenshots/w7a1_github_repository.png) |

The GitHub screenshot was recaptured after the push on December 8, 2026. It shows commit `0aaac15`, the `tests` folder, `pytest.ini`, `requirements.txt`, and the project update after the Week 7 testing commit.

## Week 7 Assignment 2 — Bug Bash and Fix Log — December 8, 2026

**Project:** Café Calle Ocho Ordering Application

**Tester:** Tested alone in the VS Code project environment

AI assistance was used to identify reproducible input and duplicate-submission risks, draft the bug-bash verification tests, implement fixes, and create the submission document.

| Bug | Area | Reproduction evidence | Severity | Fix | Regression test |
|---|---|---|---|---|---|
| #1 | `/order/new` customer name | Submit a name containing 101 characters. The old code accepted it and saved the order. | Medium | Added a 100-character maximum and validation message. | `test_bugbash_customer_name_too_long_rejected` |
| #2 | `/order/new` quantity | Submit quantity 101. The old code accepted it and saved an oversized order. | Medium | Added a maximum quantity of 100. | `test_bugbash_quantity_limit_rejected` |
| #3 | `/order/new` duplicate submission | Submit the same form token from two tabs. The old code saved duplicate orders. | High | Added a database-unique `submission_token` and duplicate-submission response. | `test_bugbash_duplicate_order_submission_rejected` |
| #4 | `/register` username | Submit a 101-character username. The old code accepted it. | Medium | Added a 100-character username maximum. | `test_bugbash_registration_username_too_long_rejected` |
| #5 | `/admin/menu/new` item name | Submit a 101-character menu-item name. The old code accepted it. | Medium | Added a 100-character menu-item-name maximum. | `test_bugbash_menu_item_name_too_long_rejected` |

The bug bash also checked the existing validation, role protection, status rollback, sold-out item, and old-link behaviors. The quantity-zero, blank-name, customer-kitchen-access, and backward-status tests all passed and required no additional application fix.

### Bug bash AI prompts

| Prompt | What Copilot produced | Decision | Why |
|---|---|---|---|
| Add pytest reproduction tests for a 101-character customer name and quantity 101. | Tests that submitted the values and checked for saved database rows. | Changed | Added exact form fields, temporary database checks, and the application's real `/order/new` route. |
| Explain how to prevent two browser tabs from submitting the same order twice. | A session-token or database-idempotency approach. | Changed | Kept database uniqueness as the durable protection and rejected duplicate submission tokens before saving order items. |
| Add a regression test for overlong usernames and menu item names. | Password and menu validation test patterns. | Changed | Matched the real `/register` and `/admin/menu/new` routes and verified no overlong row was inserted. |

Final regression verification on December 8, 2026:

```text
21 passed, 3 subtests passed in 14.70s
```

## Week 8 Assignment 1 — Deployment Preparation — December 15, 2026

**Project:** Café Calle Ocho Ordering Application

**Project option:** Option A — Café order board

| Prompt | What Copilot produced | Kept / changed / rejected | Why |
|---|---|---|---|
| Prepare the prototype for PythonAnywhere, finish the README, and make a DOCX submission document. | Inspected Flask configuration, database setup, tests, requirements, ignore rules, and existing screenshots; documented local setup and deployment steps; added a test-only customer account; prepared a DOCX with existing local screenshots and an explicit completion checklist. | Kept the deployment-preparation edits; did not claim a live deployment or invent external test evidence. | No PythonAnywhere account credentials or active Interactive 8A window were available, so deployment, phone testing, outside-user testing, and live screenshots could not be completed. |
| Make sure the project has commits and create a submission-ready document. | Added focused changes and generated `EGN475_W8A1_ZayasDaniel.docx`; ran the test suite. | Changed the document to clearly mark missing live evidence and account-specific values as pending. | The document should be completed with real account details, live-site screenshots, phone/other-tester feedback, and deployment-log results before submission. |

Verification on December 15, 2026:

```text
python -m pytest
22 passed in 18.68s
```

The existing app already reads `SECRET_KEY` from the environment, stores its database in Flask's absolute instance path, seeds the sample menu and orders, and includes the required runtime/test dependencies in `requirements.txt`; those working parts were retained. No PythonAnywhere deployment was attempted, so there are no deployment errors to report yet.
