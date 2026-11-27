
from backend.services.lead_scoring import score_lead

sample_lead = {
    "name": "Rahul Sharma",
    "company": "Individual Customer",
    "budget": 8000000,
    "requirement": (
        "Looking for a 3 BHK apartment in Pune. "
        "Wants to purchase within 30 days."
    ),
    "source": "Website",
    "message": (
        "I am interested in viewing properties "
        "this weekend. Please share available options."
    )
}

result = score_lead(sample_lead)

print("\nAI LEAD SCORING RESULT")
print("----------------------")
print(result.model_dump_json(indent=4))
