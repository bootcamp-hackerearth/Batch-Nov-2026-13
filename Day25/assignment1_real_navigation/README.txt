ASSIGNMENT 1 — REAL NAVIGATION

Files:
- assignment1_links.html (home page)
- trainees.html
- about.html

How to test:
1. Extract the ZIP file.
2. Open assignment1_links.html in a browser.
3. Click Trainees and About in the navigation menu.
4. On the home page, click “Jump to the contact section”.
5. Click the email link to open your default email application.
6. Click the MDN Web Docs link. It opens in a new tab.

Security note:
The external link uses target="_blank" with rel="noopener noreferrer".
noopener prevents the newly opened page from accessing the original page through
window.opener. noreferrer also prevents the browser from sending referrer information.

Reflection:
If absolute URLs were used for internal pages, they would point to the old domain.
After moving the site to a real domain, those links could send visitors to the wrong
website or fail. Relative links point to files using their locations within the site,
so they continue working when the whole folder is moved together.
