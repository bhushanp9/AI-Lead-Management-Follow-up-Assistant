from backend.services.ai_service import generate_ai_response


def generate_followup(lead_data: dict, interactions: list) -> str:

    conversation = "\n".join(
        [
            f"{item['type']}: {item['content']}"
            for item in interactions
        ]
    )

    instructions = """
    You are a professional sales communication assistant.

    Generate a personalized follow-up message for a potential customer.

    Requirements:
    - Use a polite and professional tone.
    - Personalize the message using customer information.
    - Refer to the customer's actual requirements.
    - Address concerns only when supported by the conversation.
    - Include a clear next step or call to action.
    - Do not invent discounts, prices or promises.
    - Keep the message concise and natural.

    Return only the follow-up message.
    """

    prompt = f"""
    Customer details:

    Name: {lead_data.get('name')}
    Company: {lead_data.get('company')}
    Requirement: {lead_data.get('requirement')}
    Budget: {lead_data.get('budget')}

    Conversation history:
    {conversation}

    Generate a suitable follow-up message.
    """

    return generate_ai_response(
        instructions=instructions,
        user_input=prompt
    )