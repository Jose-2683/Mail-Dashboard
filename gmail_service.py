from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
from google.oauth2.credentials import Credentials
import os.path

SCOPES = ['https://www.googleapis.com/auth/gmail.readonly']


def get_gmail_service():
    creds = None

    if os.path.exists('token.json'):
        creds = Credentials.from_authorized_user_file('token.json', SCOPES)

    if not creds:
        flow = InstalledAppFlow.from_client_secrets_file(
            'credentials.json',
            SCOPES
        )

        creds = flow.run_local_server(port=0)

        with open('token.json', 'w') as token:
            token.write(creds.to_json())

    service = build('gmail', 'v1', credentials=creds)

    return service


def get_priority(subject):
    text = subject.lower()

    score = 0

    if any(w in text for w in ["payment", "invoice", "salary", "urgent", "due"]):
        score += 3

    if any(w in text for w in ["project", "meeting", "report", "update"]):
        score += 2

    if any(w in text for w in ["asap", "immediately", "important", "today"]):
        score += 3

    if score >= 5:
        return "High"

    elif score >= 3:
        return "Medium"

    else:
        return "Low"


def generate_summary(subject):
    text = subject.lower()

    if "payment" in text:
        return "Payment or billing related request"

    elif "mobilization" in text:
        return "Mobilization advance request"

    elif "meeting" in text:
        return "Meeting or discussion email"

    elif "report" in text:
        return "Report or update email"

    else:
        return "General communication email"


def get_emails():
    service = get_gmail_service()

    results = service.users().messages().list(
        userId='me',
        maxResults=10
    ).execute()

    messages = results.get('messages', [])

    emails = []

    for msg in messages:

        msg_data = service.users().messages().get(
            userId='me',
            id=msg['id']
        ).execute()

        headers = msg_data.get("payload", {}).get("headers", [])

        subject = next(
            (h["value"] for h in headers if h["name"] == "Subject"),
            ""
        )

        sender = next(
            (h["value"] for h in headers if h["name"] == "From"),
            ""
        )

        date = next(
            (h["value"] for h in headers if h["name"] == "Date"),
            ""
        )

        emails.append({
            "subject": subject,
            "sender": sender,
            "date": date,
            "priority": get_priority(subject)
        })

    return emails