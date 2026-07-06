============================================================
LINKEDIN & GMAIL AUTOMATION PIPELINE (API 1 ASSESSMENT)
============================================================

PREREQUISITES:
1. Install Python 3
2. Install dependencies via terminal:
   pip install playwright
   playwright install

HOW TO RUN:
1. Open 'final_automation.py'
2. Insert your active LinkedIn 'li_at' session cookie into the LI_AT_COOKIE variable.
3. Insert your Gmail address and Google App Password into the GMAIL variables.
4. Place a sample PDF resume named 'resume.pdf' in the same directory.
5. Execute the script: python final_automation.py

FEATURES IMPLEMENTED:
- Safe LinkedIn session bypass using cookie injection (avoids CAPTCHAs).
- Dynamic full-page text scraping filtered for posts from the last 24 hours.
- Regular Expression (Regex) email harvesting targeting "Java Developer" and "Contract".
- Direct connection to Google SMTP mail relay servers to attach resumes and dispatch applications seamlessly.