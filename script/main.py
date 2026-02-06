import os
import json
import time
from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build

# If you need to send or delete mail later, change this to .../auth/gmail.modify
SCOPES = ["https://www.googleapis.com/auth/gmail.readonly"]


def get_gmail_service():
    creds = None
    # token.json stores your long-lived Refresh Token after the first run
    if os.path.exists("token.json"):
        creds = Credentials.from_authorized_user_file("token.json", SCOPES)

    # If there are no (valid) credentials, handle login or refresh
    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            print("Refreshing access token...")
            creds.refresh(Request())
        else:
            print("Logging in for the first time...")
            flow = InstalledAppFlow.from_client_secrets_file("credentials.json", SCOPES)
            # prompt='consent' forces Google to provide the Refresh Token
            creds = flow.run_local_server(
                port=0, prompt="consent", access_type="offline"
            )

        # Save the credentials for next time
        with open("token.json", "w") as token:
            token.write(creds.to_json())

    return build("gmail", "v1", credentials=creds)


def main():
    while True:
        try:
            service = get_gmail_service()
            # Fetch the 5 most recent messages
            results = (
                service.users().messages().list(userId="me", maxResults=5).execute()
            )
            messages = results.get("messages", [])

            if not messages:
                print("No messages found.")
            else:
                print(f"--- Latest 5 Emails at {time.ctime()} ---")
                for msg in messages:
                    # Get the full message details
                    full_msg = (
                        service.users()
                        .messages()
                        .get(userId="me", id=msg["id"])
                        .execute()
                    )
                    snippet = full_msg.get("snippet", "No snippet available")
                    print(f"- ID: {msg['id']} | Snippet: {snippet[:50]}...")

            # Wait 5 minutes before checking again
            print("\nSleeping for 5 minutes...\n")
            time.sleep(300)

        except Exception as e:
            print(f"An error occurred: {e}")
            time.sleep(60)  # Wait a minute before retrying on error


if __name__ == "__main__":
    main()
