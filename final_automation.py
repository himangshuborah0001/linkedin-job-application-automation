import asyncio
import urllib.parse
import re
import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from email.mime.base import MIMEBase
from email import encoders
from playwright.async_api import async_playwright

# ================= CONFIGURATION =================
LI_AT_COOKIE = "PASTE_YOUR_LINKEDIN_LI_AT_COOKIE_HERE"
GMAIL_USER = "your_email@gmail.com"
GMAIL_APP_PASSWORD = "your_16_character_app_password"
RESUME_FILENAME = "resume.pdf"
# =================================================

KEYWORDS = '"Java Developer" "Contract"'
ENCODED_KEYWORDS = urllib.parse.quote(KEYWORDS)
SEARCH_URL = f"https://www.linkedin.com/search/results/content/?keywords={ENCODED_KEYWORDS}&datePosted=%22past-24h%22&sortBy=%22date_posted%22"
EMAIL_REGEX = r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}'

def send_email_to_recruiter(recruiter_email):
    """Connects directly to Gmail backend and sends the application email."""
    msg = MIMEMultipart()
    msg['From'] = GMAIL_USER
    msg['To'] = recruiter_email
    msg['Subject'] = "Application for Java Developer Role - Contract Position"

    # The formal body text of your email
    body = """Dear Hiring Team / Recruiter,

I hope this email finds you well. 

I recently noticed your job posting on LinkedIn for a Contract Java Developer position and wanted to submit my profile for your consideration. With strong experience in Java development and building scalable applications, I am confident I can add immediate value to your project.

Please find my resume attached to this email containing my full career history and skill breakdown. I am available for an interview immediately.

Best regards,
[Your Name]
"""
    msg.attach(MIMEText(body, 'plain'))

    # Read the local PDF file and attach it to the email
    try:
        with open(RESUME_FILENAME, "rb") as attachment:
            part = MIMEBase("application", "octet-stream")
            part.set_payload(attachment.read())
            encoders.encode_base64(part)
            part.add_header("Content-Disposition", f"attachment; filename={RESUME_FILENAME}")
            msg.attach(part)
    except FileNotFoundError:
        print(f"❌ Error: Could not find '{RESUME_FILENAME}' in your folder. Email not sent.")
        return

    # Log into Google's SMTP Server and send
    try:
        server = smtplib.SMTP("smtp.gmail.com", 587)
        server.starttls()  # Upgrade connection to secure encryption
        server.login(GMAIL_USER, GMAIL_APP_PASSWORD)
        server.sendmail(GMAIL_USER, recruiter_email, msg.as_string())
        server.quit()
        print(f"✅ Success! Application sent completely to: {recruiter_email}")
    except Exception as e:
        print(f"❌ Failed to send email to {recruiter_email}. Error: {e}")

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=False)
        context = await browser.new_context()
        
        await context.add_cookies([{
            'name': 'li_at',
            'value': LI_AT_COOKIE,
            'domain': '.www.linkedin.com',
            'path': '/'
        }])
        
        page = await context.new_page()
        print("Searching LinkedIn for recruiters...")
        await page.goto(SEARCH_URL)
        await page.wait_for_timeout(7000)
        
        await page.evaluate("window.scrollTo(0, 800);")
        await page.wait_for_timeout(3000)
        
        page_text = await page.locator("body").inner_text()
        found_emails = list(set(re.findall(EMAIL_REGEX, page_text)))
        
        await browser.close()
        
        print(f"\n--- Processing {len(found_emails)} Extracted Recruiters ---")
        for email in found_emails:
            print(f"Preparing package for: {email}")
            send_email_to_recruiter(email)
        print("-------------------------------------------\nAll tasks finished!")

if __name__ == "__main__":
    asyncio.run(main())