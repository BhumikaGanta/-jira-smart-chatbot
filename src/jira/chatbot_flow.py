from .issue_search import search_issue
from .issue_creator import create_issue

def handle_user_question(user_text: str) -> str:
    """
    Core chatbot decision logic:
    1. Search Jira for existing tickets
    2. If found, return ticket links
    3. If not found, create a new Jira ticket
    """

    if not user_text or not user_text.strip():
        return "❌ Please provide a valid issue description."

    # Step 1: Search for existing Jira issues
    issues = search_issue(user_text)

    # Step 2: If issues found, return their links
    if issues:
        response = ["✅ I found existing Jira ticket(s):\n"]
        for issue in issues:
            key = issue["key"]
            response.append(
                f"- https://easiraleigh.atlassian.net/browse/{key}"
            )
        return "\n".join(response)

    # Step 3: If no issues found, create a new ticket
    issue_key = create_issue(
        summary=user_text,
        description=f"Auto-created from chatbot input: {user_text}"
    )

    return (
        "❌ No matching Jira ticket was found.\n"
        "✅ A new Jira ticket has been created for you:\n"
        f"https://easiraleigh.atlassian.net/browse/{issue_key}"
    )