# W8A2 Demo Scripts

## Recording 1: Live in-class presentation

Target time: 5:00

### 0:00-0:30 | The problem

"Cuban cafés often have a fast pickup counter, but customers and staff can lose track of what was ordered, whether it is ready, and whether the menu is current. Café Calle Ocho gives customers a simple way to place an order and gives staff one place to update it."

### 0:30-1:00 | Who it is for

"Café Calle Ocho has two roles. Customers need to browse the menu, place pickup orders, and check status. Staff need to see the oldest order, mark it through preparation, and update menu items and availability."

### 1:00-3:00 | Live demo

Start on the live PythonAnywhere link. Do not switch to the laptop server.

1. Sign in as `test-customer` / `Customer12345`.
2. Open the menu.
3. Add two Cortaditos to the order and submit it.
4. Open My Orders and show the submitted order and its `Received` status.
5. Sign out.
6. Sign in as `admin` / `Admin12345`.
7. Open the kitchen board.
8. Find the oldest order, open it, and show the status control.
9. Change it to `Ready` if a change is safe and then show the updated status.

Say:

"This is one complete customer-and-staff task. The customer submits two Cortaditos and confirms the order; staff then finds the order and advances it to Ready."

Do not leave changed data in a live production record or expose a real secret. Use only the demo account during the presentation.

### 3:00-4:00 | What you learned

"User feedback showed a real usability problem. Alex took 45 seconds to find Drinks, and Maria took 55 seconds. I added category jump buttons and stronger category headings. Here is the before view, and here is the improved view: the customer can jump directly to the matching section."

Keep this section evidence-based: use the saved before-and-after screenshots if they are available. If the screenshots cannot be shown, describe only the implemented change and recorded feedback.

### 4:00-4:30 | Copilot

"Copilot helped draft tests and review implementation details. It was wrong once in a staff-kitchen test draft: it did not ensure the staff role was signed in or test the customer denial correctly. I caught it by checking the route access guard and the real test fixture, then revised the test setup. I kept the staff-success check and added a separate wrong-role check."

### 4:30-5:00 | Next steps

"Next, I would verify deployment from a phone, test the ordering flow with an outside tester, and improve unavailable-item handling and confirmation. The app is currently available at [say and display the public live URL]."

If it breaks:

"The live presentation encountered an issue, so I am switching to the backup video."

Stop. Do not debug or restart the page during the presentation.

## Recording 2: 3-5 minute backup video

Title: `EGN 475 final demo: Café Calle Ocho`

Target time: 4:00

Record at 1080p with a clear face or microphone, zoomed out enough to see the full page. Prepare an unlisted YouTube upload or an unrestricted link using OneDrive or Google Drive. Download or keep the original `.mp4` locally.

### 0:00-0:20 | Introduce the app

"Hi, this is Daniel Zayas's final demo for Café Calle Ocho."

### 0:20-0:50 | Problem and users

"Café order information can become difficult to track between customers and staff. Café Calle Ocho helps customers place pickup orders and check status, while staff manage orders and menu items."

### 0:50-2:50 | Live or recorded workflow

Show the customer and staff tasks:

1. Register or sign in as `test-customer`.
2. Browse the menu.
3. Add two Cortaditos.
4. Submit the order.
5. Show My Orders and the status.
6. Sign out and sign in as `admin`.
7. Open the kitchen board.
8. Find an order and change its status to Ready.

Narrate what is visible rather than reading the screen. If the public app is unavailable, state clearly that the recording is of the locally tested prototype and do not call it a live deployment.

### 2:50-3:25 | Usability finding

"Alex found the Drinks section after 45 seconds and Maria after 55 seconds. Both needed to pause or search for it. I added category jump buttons and made category headings easier to recognize. I kept the Cuban sandwich price unchanged because both testers found it quickly."

### 3:25-3:45 | Copilot

"A Copilot-generated staff test draft used assumptions that did not prove staff access. I checked the route guard and test fixture, and corrected the test to sign in as staff and separately deny customer access."

### 3:45-4:30 | Next steps and link

"My next steps are live deployment, phone testing, outside-tester feedback, and testing unavailable-item handling and confirmation. The public link is [display verified URL]."

End only after showing the title and public link on screen.

## Before recording

- Confirm the live URL opens in a private browser window.
- Create or identify test orders before recording.
- Use one browser profile and sign out before changing roles.
- Practice the customer-to-staff workflow at least once.
- Keep the live demo under 5:00 and the backup under 5:00.
- Test that the uploaded link is accessible without signing in.
- Keep a local `.mp4` copy on the presentation laptop.
- Do not present the local prototype as live or deployed unless the public PythonAnywhere URL has been verified.
