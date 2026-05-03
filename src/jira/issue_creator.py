import os
from .jira_client import jira_post
from dotenv import load_dotenv

load_dotenv()

PROJECT_KEY = os.getenv("JIRA_PROJECT_KEY")
JIRA_DOMAIN = os.getenv("JIRA_DOMAIN")

def create_issue(summary, description="Created by Jira Smart Chatbot"):
    payload = {
        "fields": {
            "project": {"key": PROJECT_KEY},
            "summary": summary,
            "description": description,
            "issuetype": {"name": "Task"}
        }
    }

    issue = jira_post("/rest/api/3/issue", payload)

    issue_key = issue["key"]
    print("✅ Jira ticket created successfully:")
    print(f"{JIRA_DOMAIN}/browse/{issue_key}")

    return issue_key