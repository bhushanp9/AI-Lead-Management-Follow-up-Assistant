
from backend.services.ai_service import generate_ai_response

result = generate_ai_response(
    instructions="""
    You are an expert AI sales assistant.
    Give clear and practical business advice.
    """,
    user_input="""
    Explain how AI can help a real estate company
    manage customer leads and improve sales.
    """
)

print("\nGEMINI AI RESPONSE:\n")
print(result)
