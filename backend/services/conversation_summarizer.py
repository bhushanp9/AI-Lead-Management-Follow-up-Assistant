from backend.services.ai_service import generate_ai_response


def summarize_conversation(interactions: list) -> str:

    conversation = "\n".join(
        [
            f"{item['type']}: {item['content']}"
            for item in interactions
        ]
    )

    instructions = """
    You are an expert sales conversation analyst.

    Analyze the customer conversation and provide:

    1. Conversation summary
    2. Customer requirements
    3. Budget information
    4. Customer concerns or objections
    5. Purchase intent
    6. Pending questions
    7. Recommended next action

    Do not invent information.
    If information is missing, clearly mention it.
    Use professional and concise language.
    """

    return generate_ai_response(
        instructions=instructions,
        user_input=conversation
    )