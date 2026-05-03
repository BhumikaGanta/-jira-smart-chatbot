from src.jira.chatbot_flow import handle_user_question
from src.jira.jira_client import jira_get

if __name__ == "__main__":
    # Try a simple search JQL
    user_input = "login screen not working"
    print("====== JIRA SMART CHATBOT ======\n")
    print("User:", user_input)
    response = handle_user_question(user_input)
    print("\nChatbot:", response)