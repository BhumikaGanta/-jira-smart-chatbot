import os
from dotenv import load_dotenv
from .jira_client import jira_get
load_dotenv()

PROJECT_KEY = os.getenv("JIRA_PROJECT_KEY")
JIRA_DOMAIN = os.getenv("JIRA_DOMAIN")

def search_issue(query):
    jql = f'project = {PROJECT_KEY} AND summary ~ "{query}"'

    data = jira_get(
        "/rest/api/3/search",
        params={"jql": jql, "maxResults": 10}
    )

    issues = data.get("issues", [])

    if not issues:
        print("✅ No matching Jira tickets found.")
        return []

    print("\n🔍 Matching Jira Tickets:\n")
    for issue in issues:
        key = issue["key"]
        summary = issue["fields"]["summary"]
        status = issue["fields"]["status"]["name"]

        print(f"{key} | {status} | {summary}")
        print(f"{JIRA_DOMAIN}/browse/{key}\n")

    return issues