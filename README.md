# IT 120 Django SMS Gateway

A Django web application for composing and submitting SMS messages through the TextBee gateway. It validates recipient numbers and message content, displays the submission result, and keeps a local record of recent attempts.

## Objectives

- Build a web application with Django.
- Validate phone numbers and SMS message content before submission.
- Integrate an external SMS provider using environment-based credentials.
- Give users clear feedback while distinguishing provider submission from confirmed delivery.
- Record SMS attempts and verify form validation with automated tests.

## Features

- International (`+` followed by 8–15 digits) and Philippine local (`09` followed by 9 digits) recipient formats.
- Normalization of spaces, hyphens, and parentheses in phone numbers.
- Required-message and 1,000-character validation.
- Live recipient and message preview with a character counter.
- TextBee submission feedback and recent SMS history.
- CSRF-protected form submissions.

## Technology

- Python and Django
- SQLite
- HTML, CSS, and JavaScript
- TextBee SMS Gateway API
- `requests` for HTTP requests and `python-dotenv` for local environment configuration

## Project structure

```text
.
├── manage.py
├── requirements.txt
├── sms_project/
│   ├── settings.py
│   └── urls.py
└── sms_app/
    ├── forms.py
    ├── models.py
    ├── services.py
    ├── tests.py
    ├── urls.py
    ├── views.py
    ├── migrations/
    └── templates/sms_app/index.html
```

## SMS workflow

1. The user opens the SMS page.
2. The user enters a recipient number and writes a message; the preview updates as they type.
3. Django validates the recipient and message, normalizing supported phone-number separators.
4. If valid, the view submits the recipient and message to TextBee.
5. TextBee's response is recorded as submitted or failed in the local SMS history.
6. The page displays the result and the ten most recent attempts.

## Setup and run locally

Use Python and PowerShell from the project directory:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
Copy-Item .env.example .env
```

Edit `.env` and set your own values:

```dotenv
DJANGO_SECRET_KEY=replace-with-a-long-random-secret
DEBUG=True
TEXTBEE_API_KEY=your-textbee-api-key
TEXTBEE_DEVICE_ID=your-textbee-device-id
```

Keep `.env` private; it is excluded by `.gitignore`. Do not put real credentials in source files or commit them.

Initialize the database and start the development server:

```powershell
python manage.py migrate
python manage.py runserver
```

Open <http://127.0.0.1:8000/> in a browser.

## TextBee configuration

1. Create or configure a TextBee account and gateway device according to the provider's instructions.
2. Obtain the API key and device ID for that device.
3. Put them in the local `.env` file as `TEXTBEE_API_KEY` and `TEXTBEE_DEVICE_ID`.
4. Keep the gateway device available and use an authorized test recipient.

The app sends requests to TextBee's configured endpoint using the API key in the `x-api-key` header. The device ID is included in the request when configured. Without an API key, the app reports that the SMS service is not configured.

## Tests

Run the automated tests with:

```powershell
python manage.py test
```

Latest local result: **7 tests passed**. The tests cover:

1. Accepting an international phone number.
2. Accepting a Philippine local phone number.
3. Normalizing phone-number formatting.
4. Rejecting an invalid phone number.
5. Requiring both recipient and message.
6. Rejecting a whitespace-only message.
7. Rejecting a message longer than 1,000 characters.

These are form-validation unit tests; they do not send SMS messages or test live TextBee credentials.

## Team contributions

- **Kivenn:** Django setup, TextBee API integration, input validation, and SMS history model.
- **Kent:** UI polish and live preview, automated form tests, and README documentation.

## Limitations and security notes

- A successful TextBee API response means the request was accepted or queued; it does not confirm delivery by the carrier. Delivery receipts are not tracked.
- Live sending requires valid TextBee credentials, an available gateway device, network access, and an authorized recipient.
- Only the documented international and Philippine local phone-number formats are accepted.
- History is stored in the local SQLite database, and the page displays only the ten most recent attempts.
- Automated tests cover form validation only; provider/API behavior is not covered by automated integration tests.
- This project is intended for local/course use. The current development settings use `DEBUG=True`, an insecure fallback secret, and no user authentication or rate limiting. Configure production security controls before any public deployment.
