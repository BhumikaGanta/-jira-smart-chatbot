import os
import requests
from requests.auth import HTTPBasicAuth
from dotenv import load_dotenv

load_dotenv()

def clean_env(value: str | None) -> str:
    if not value:
        raise ValueError("Missing required environment variable")
    return value.strip().strip('"').strip("'")

JIRA_DOMAIN = clean_env(os.getenv("JIRA_DOMAIN"))
EMAIL = clean_env(os.getenv("JIRA_EMAIL"))
API_TOKEN = clean_env(os.getenv("JIRA_API_TOKEN"))

auth = HTTPBasicAuth(EMAIL, API_TOKEN)

headers = {
    "Accept": "application/json",
    "Content-Type": "application/json"
}

def jira_get(url, params=None):
    response = requests.get(
        f"{JIRA_DOMAIN}{url}",
        headers=headers,
        auth=auth,
        params=params,
        timeout=60
    )
    response.raise_for_status()
    return response.json()

def jira_post(url, payload):
    response = requests.post(
        f"{JIRA_DOMAIN}{url}",
        headers=headers,
        auth=auth,
        json=payload,
        timeout=15
    )
    response.raise_for_status()
    return response.json()
if __name__ == "__main__":
    # Test connection: fetch current user info
    try:
        user = jira_get("/rest/api/3/myself")
        print("Jira connection OK. User:", user.get("displayName", user))
    except Exception as e:
        print("Jira connection failed:", e)