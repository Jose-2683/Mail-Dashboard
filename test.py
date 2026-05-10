from gmail_service import get_emails

emails = get_emails()

for e in emails:
    print(e)