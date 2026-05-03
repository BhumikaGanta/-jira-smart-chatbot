import os
from jira_client import jira_get
from dotenv import load_dotenv

load_dotenv()

BOARD_ID = os.getenv("JIRA_BOARD_ID")
JIRA_DOMAIN = os.getenv("JIRA_DOMAIN")

def fetch_board_issues():
    start_at = 0
    max_results = 50

    print("Fetching issues from Jira board...\n")

    while True:
        data = jira_get(
            f"/rest/agile/1.0/board/{BOARD_ID}/issue",
            params={"startAt": start_at, "maxResults": max_results}
        )

        issues = data.get("issues", [])
        if not issues:
            break

        for issue in issues:
            key = issue["key"]
            summary = issue["fields"]["summary"]
            status = issue["fields"]["status"]["name"]
            print(f"{key} | {status} | {summary}")
            print(f"{JIRA_DOMAIN}/browse/{key}\n")

        start_at += max_results
