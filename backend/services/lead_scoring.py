
from backend.schemas import LeadScoringResult
from backend.services.ai_service import get_ai_client, MODEL


def score_lead(lead_data: dict) -> LeadScoringResult:
    """
    Analyze a business lead using Gemini
    and return a structured scoring result.
    """

    client = get_ai_client()

    instructions = """
    You are an expert sales lead qualification assistant.

    Analyze customer information and evaluate their
    likelihood of purchasing a product or service.

    Scoring guidelines:
    - 80 to 100: Hot lead
    - 50 to 79: Warm lead
    - 0 to 49: Cold lead

    Evaluate:
    1. Customer purchase intent.
    2. Budget clarity.
    3. Requirement clarity.
    4. Purchase timeline.
    5. Engagement level.

    Important rules:
    - Never invent missing customer information.
    - Do not assume that a large budget guarantees a sale.
    - If information is insufficient, use Unknown purchase intent.
    - Explain the score using available evidence.
    - Keep recommendations practical.
    """

    prompt = f"""
    Analyze this customer lead:

    Name: {lead_data.get('name')}
    Company: {lead_data.get('company')}
    Budget: {lead_data.get('budget')}
    Requirement: {lead_data.get('requirement')}
    Source: {lead_data.get('source')}
    Customer message: {lead_data.get('message')}
    """

    response = client.models.generate_content(
        model=MODEL,
        contents=prompt,
        config={
            "system_instruction": instructions,
            "response_mime_type": "application/json",
            "response_schema": LeadScoringResult
        }
    )

    return LeadScoringResult.model_validate_json(response.text)
