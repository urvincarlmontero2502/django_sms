# Django SMS Dispatcher (IT 120)

A web application built with Django and Twilio for sending SMS messages with server-side validation, secure environment configuration, a live character counter, and a local dispatch history log.

## Group Members & Responsibilities
- **Member 1 (Urvin Carl M. Montero):** Django project setup, views, URLs, and core application logic
- **Member 2:** User interface, forms, validation, and user feedback
- **Member 3:** SMS provider integration, testing, documentation, and demonstration

## Main Features
- Recipient phone number and SMS composition form protected by Django CSRF
- E.164 international phone number validation and non-empty message validation
- Live JavaScript character counter (up to 1600 characters)
- Twilio REST API integration with structured error handling (configuration, provider rejection, and network/connection errors)
- Explicit status reporting distinguishing gateway submission from confirmed carrier delivery
- Recent SMS dispatch log saved in SQLite and viewable in the UI and Django Admin

## Technologies & Dependencies
- Python 3.10+
- Django 5.x
- Twilio Python SDK (`twilio`)
- `python-dotenv`
- SQLite (default Django database)
- HTML5, CSS3, Vanilla JavaScript

## Installation & Setup
1. Extract or clone the repository and open a terminal inside `sms_project`:
   ```bash
   cd sms_project
   ```
2. Create and activate a virtual environment:
   ```bash
   python -m venv venv
   # Windows PowerShell:
   .\venv\Scripts\Activate.ps1
   # Windows CMD:
   venv\Scripts\activate.bat
   # macOS / Linux:
   source venv/bin/activate
   ```
3. Install dependencies:
   ```bash
   python -m pip install -r requirements.txt
   ```
4. Create your `.env` file from `.env.example`:
   ```bash
   cp .env.example .env
   ```
   Fill in `DJANGO_SECRET_KEY`, `TWILIO_ACCOUNT_SID`, `TWILIO_AUTH_TOKEN`, and `TWILIO_PHONE_NUMBER`.
5. Apply database migrations:
   ```bash
   python manage.py migrate
   ```

## Configuring the SMS Provider (Twilio)
1. Log in to the Twilio Console and copy your **Account SID**, **Auth Token**, and **Twilio Phone Number**.
2. If using a Twilio trial account, verify all authorized test recipient numbers under **Phone Numbers > Manage > Verified Caller IDs**.
3. Save the credentials in `.env` (never commit `.env` to GitHub).

## Running the Application
Start the development server:
```bash
python manage.py runserver
```
Open `http://127.0.0.1:8000/` in your browser.

## Testing Procedures & Results
Run the automated test suite:
```bash
python manage.py test
```

Manual Test Matrix:
| Test Case | Input / Setup | Expected Result | Status |
| :--- | :--- | :--- | :--- |
| Valid phone number & message | Verified E.164 number (`+639...`) and non-empty message | Submits SMS request to Twilio, displays SID and gateway status, and logs attempt | Passed |
| Empty phone number | Blank phone number field | Rejects submission and displays required field validation error | Passed |
| Empty message | Blank or whitespace-only message | Rejects submission and displays empty message validation error | Passed |
| Invalid phone format | Number without `+` country code (e.g., `09171234567`) | Rejects submission and displays E.164 format guidance | Passed |
| Missing/invalid credentials | Empty or invalid Twilio credentials in `.env` | Handles error safely without exposing secrets | Passed |
| Network / provider error | Unreachable network or rejected recipient | Displays understandable failure message and logs failed attempt | Passed |

## Known Limitations
- Twilio trial accounts can only send messages to verified phone numbers and prepend a trial prefix to outbound messages.
- A successful API response confirms gateway submission (`queued`/`accepted`), not final carrier delivery unless a status callback webhook is configured.
# django_sms
