import json
import os
import google.oauth2.credentials
from google_auth_oauthlib.flow import InstalledAppFlow

# YouTube upload scope
SCOPES = ["https://www.googleapis.com/auth/youtube.upload"]

def main():
    # Load your OAuth client credentials
    flow = InstalledAppFlow.from_client_secrets_file(
        "credentials.json", SCOPES
    )

    print("Opening browser for authentication...")
    creds = flow.run_console()

    # Save token.json
    with open("token.json", "w") as token:
        token.write(creds.to_json())

    print("\nSUCCESS! token.json saved. Upload it to GitHub Secrets.")
    print("\nYour REFRESH TOKEN is:")
    print(json.loads(creds.to_json())["refresh_token"])

if __name__ == "__main__":
    main()
