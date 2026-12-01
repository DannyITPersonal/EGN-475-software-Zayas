# EGN 475 Week 6 Assignment 2 — Usability Test Worksheet

**Project:** Café Calle Ocho Ordering Application  
**Tester:** ______________________________  
**Date:** ______________________________  
**Facilitator:** ______________________________

> Complete this worksheet using observations from three people who are not in the class. Do not fill in results, findings, or fixes until they have actually been observed.

## 1. Test preparation

Before each test:

- Confirm the Flask app opens and the customer and staff accounts can sign in.
- Confirm the menu contains cortaditos and pastelitos.
- Prepare at least two customer orders, with a known owner for each. Ensure one is older than the others and note its current status.
- Give each tester their own customer username for Task 1; usernames must be unique.
- Keep the staff credentials available to the facilitator for Tasks 3 and 4.
- Do not run `flask init-db` on a database containing data you need; initialization recreates the schema and sample data.

### Prepared local test environment

- Test app: `http://127.0.0.1:5001/`
- Dedicated test database: `instance/w6a2_test.sqlite`
- This is separate from the regular application database, `instance/cafe.sqlite`.
- Task 1: have each tester register a new, unique account and place the order in that account.
- Task 2: sign out of the Task 1 account, then sign in as the prepared `testcustomer` account to check its existing order.
- Tasks 3–4: sign in as the prepared `teststaff` account.
- Share the test account passwords verbally with testers; they are test-only credentials and are intentionally not written in this tracked worksheet.

| Test data | Prepared value |
|---|---|
| Customer account for Task 2 | `testcustomer` |
| Staff account for Tasks 3–4 | `teststaff` |
| Oldest order | #104, owned by `testcustomer`, placed 2026-11-30, status `preparing`, contains Cortadito |
| Other prepared order | #105, owned by `othercustomer`, placed 2026-12-01, status `received`, contains Guava Pastelito |
| Cortadito in menu | `Cortadito` (one item; Task 1 asks for quantity 2) |
| Pastelito in menu | `Guava Pastelito`, currently $3.00 |
| Task 3 initial state | Oldest order #104 is `preparing`, so staff can move it to `ready` |

After each participant, reset the shared tasks' starting state before the next participant. This preserves order #104 as the oldest task and restores the pastelito price:

```powershell
.\venv\Scripts\python.exe -c "import sqlite3; c=sqlite3.connect('instance/w6a2_test.sqlite'); c.execute('UPDATE orders SET status=? WHERE id=?', ('preparing',104)); c.execute('UPDATE menu_items SET price_cents=? WHERE id=?', (300,3)); c.commit(); c.close()"
```

Do not delete the participant-created account or order until their observations are recorded. Each participant must register with a different username.

### Application setup screenshots

These are screenshots of the prepared application UI, captured before participant sessions. They document the pages available for the test; they are **not** participant results and are **not** before/after evidence for usability findings.

| Page | Screenshot |
|---|---|
| Guest home | [guest_home.png](./iteration_screenshots/w6a2_prep/guest_home.png) |
| Menu, including Cortadito and Guava Pastelito | [menu.png](./iteration_screenshots/w6a2_prep/menu.png) |
| Registration form | [registration_form.png](./iteration_screenshots/w6a2_prep/registration_form.png) |
| Place order form | [place_order.png](./iteration_screenshots/w6a2_prep/place_order.png) |
| Customer order history | [customer_orders.png](./iteration_screenshots/w6a2_prep/customer_orders.png) |
| Staff kitchen board | [kitchen_board.png](./iteration_screenshots/w6a2_prep/kitchen_board.png) |
| Staff menu administration | [menu_admin.png](./iteration_screenshots/w6a2_prep/menu_admin.png) |
| Edit Guava Pastelito form | [edit_pastelito.png](./iteration_screenshots/w6a2_prep/edit_pastelito.png) |

| Test data | Value / notes |
|---|---|
| Customer account created by tester | |
| Staff account used for Tasks 3–4 | |
| Older order number and owner | |
| Older order's starting status | |
| Other order number and owner | |
| Menu item name as shown for cortadito | |
| Menu item name as shown for pastelito | |

## 2. Introduction to read aloud

> I am testing the app, not you. Please say what you are thinking as you go. I will not help, so do what you would do at home. There are no right or wrong answers. Your feedback will help improve the application.

Do not explain where features are or how the application works. If a tester is stuck for two minutes, record the task as failed and move on.

## 3. Task script and success criteria

| Task | Read this to the tester | Role | Successful result |
|---|---|---|---|
| 1 | You are visiting Café Calle Ocho for the first time. Create an account and order two cortaditos. | Customer | Tester creates an account and submits an order containing two cortaditos. |
| 2 | You placed an order earlier. Find out whether your order is ready. | Customer | Tester finds their order and correctly identifies its current status. |
| 3 | You are working at the café. Find the oldest order and mark it as ready. | Staff | Tester identifies the oldest order and changes its status to Ready. |
| 4 | The café has changed its pricing. Update the price of a pastelito to $1.75. | Staff | Tester finds the pastelito, changes its price to $1.75, and saves the change. |

## 4. Test results

Record the actual outcome, elapsed time, and what the tester said or did. Use **Success** for completion without help, **With help** for completion after assistance, or **Failed** if not completed within the allowed time. If evidence is insufficient to determine whether the success criteria were met, record **Unverified** and do not count it as a success.

| Tester | Task | Result (Success / With help / Failed) | Time | What they said or did (observed only) |
|---|---|---|---|---|
| Tester 1 | Task 1 | Success (account and order verified) | 1 min (reported) | Registered `customer1`; app/database confirmed order #106 contains 2 Cortaditos and status `received`. |
| Tester 1 | Task 2 | Unverified (Success was selected, but the status answer was not captured) | 30 seconds (reported) | Tester logged in and opened My Orders. Test database shows the order status was `preparing`, but the tester's answer was not observed, so correct identification cannot be verified. |
| Tester 1 | Task 3 | Failed (did not submit Mark Ready) | 1 min (reported) | Tester looked at an order number but did not complete the status change. Test database confirmed oldest order #104 remained `preparing`; facilitator confirmed no Mark Ready action was submitted. |
| Tester 1 | Task 4 | Failed (target price not reached) | 1 min (reported) | Facilitator reported `$5.00`, not the requested `$1.75`; test database still shows Guava Pastelito at `$3.00`, so no successful save was verified. |
| Tester 2 | Task 1 | | | |
| Tester 2 | Task 2 | | | |
| Tester 2 | Task 3 | | | |
| Tester 2 | Task 4 | | | |
| Tester 3 | Task 1 | | | |
| Tester 3 | Task 2 | | | |
| Tester 3 | Task 3 | | | |
| Tester 3 | Task 4 | | | |

**Additional comments from testers:**

- Tester 1:
- Tester 2:
- Tester 3:

## 5. Usability findings

Only list problems supported by the observations above. Severity: **1** cosmetic, **2** minor, **3** major, **4** blocks the task.

| # | Observed problem | Testers affected | Severity (1–4) | Heuristic broken | Suggested fix |
|---|---|---:|---:|---|---|
| 1 | | | | | |
| 2 | | | | | |
| 3 | | | | | |
| 4 | | | | | |

Possible heuristics include visibility of system status, match between system and real world, user control and freedom, consistency and standards, error prevention, recognition rather than recall, and helping users recognize and recover from errors. Select the heuristic that best fits the observed problem.

## 6. Select and verify two fixes

Choose the two findings with the highest severity. If severity ties, prioritize findings affecting more testers or blocking task completion. Do not invent findings to fill this section.

| Fix order | Finding # | Reason for priority | Planned change |
|---|---:|---|---|
| 1 | | | |
| 2 | | | |

| Finding # | Before screenshot path | After screenshot path | Verification performed |
|---|---|---|---|
| 1 | | | |
| 2 | | | |

Commit each fix separately after it is implemented and tested. Suggested commit message format:

```text
Fix finding 1: <brief description>
Fix finding 2: <brief description>
```

## 7. Usability testing summary

Write one paragraph of **100–150 words** for the business owner. Replace all prompts with actual observations and fixes before submitting.

> I conducted usability testing with three people who were not enrolled in the class to evaluate the Café Calle Ocho application. Each tester completed four tasks covering customer registration, placing an order, checking order status, and staff management of orders and menu items. The testing showed that [describe what worked well based on observations]. The most important problems I observed were [first actual problem] and [second actual problem]. I addressed these problems by [first implemented fix] and [second implemented fix]. I tested the improvements by [describe actual verification]. Overall, [describe the evidence-based outcome]. In the future, I would test [next feature or improvement].

**Word count after completing:** ______

## 8. AI log

Record only AI prompts and suggestions actually used for the two fixes. If no AI assistance is used for the fixes, write **No AI used.**

| Prompt actually used | What the AI produced | Kept, changed, or rejected | Why |
|---|---|---|---|
| | | | |
| | | | |

## 9. Final PDF checklist

Assemble sections in this order:

- [ ] Task Script: four tasks, success criteria, and introduction.
- [ ] Test Results: all 12 actual results, times, and observations.
- [ ] Findings: observed problems, affected testers, severity, heuristics, and suggested fixes.
- [ ] Fixes: two fixes, two before screenshots, and two after screenshots.
- [ ] Summary: one completed paragraph of 100–150 words.
- [ ] AI Log: actual prompts/results, or “No AI used.”
- [ ] GitHub: link to the project repository.
- [ ] Export as `EGN475_W6A2_ZayasDaniel.pdf`.
