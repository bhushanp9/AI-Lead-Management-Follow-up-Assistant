
from fastapi import FastAPI, Depends, HTTPException, status
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session

from backend.database import Base, engine, get_db
from backend import models

from backend.schemas import (
    LeadCreate,
    LeadUpdate,
    LeadResponse,
    InteractionCreate,
    InteractionResponse
)

from backend.services.lead_scoring import score_lead
from backend.services.conversation_summarizer import summarize_conversation
from backend.services.followup_generator import generate_followup


# ==========================================
# DATABASE INITIALIZATION
# ==========================================

Base.metadata.create_all(bind=engine)


# ==========================================
# FASTAPI INITIALIZATION
# ==========================================

app = FastAPI(
    title="AI Lead Management Assistant",
    description="AI-powered lead management and follow-up platform",
    version="1.0.0"
)


# ==========================================
# CORS CONFIGURATION
# ==========================================

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:8501",
        "http://127.0.0.1:8501"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)


# ==========================================
# HEALTH CHECK
# ==========================================

@app.get("/")
def home():
    return {
        "message": "AI Lead Management Assistant API",
        "status": "running",
        "version": "1.0.0"
    }


# ==========================================
# CREATE LEAD
# ==========================================

@app.post(
    "/leads",
    response_model=LeadResponse,
    status_code=status.HTTP_201_CREATED
)
def create_lead(
    lead: LeadCreate,
    db: Session = Depends(get_db)
):

    existing_lead = db.query(models.Lead).filter(
        models.Lead.email == str(lead.email)
    ).first()

    if existing_lead:
        raise HTTPException(
            status_code=409,
            detail="A lead with this email already exists"
        )

    new_lead = models.Lead(
        name=lead.name,
        email=str(lead.email),
        phone=lead.phone,
        company=lead.company,
        requirement=lead.requirement,
        budget=lead.budget,
        source=lead.source,
        status=lead.status
    )

    db.add(new_lead)
    db.commit()
    db.refresh(new_lead)

    return new_lead


# ==========================================
# GET ALL LEADS
# ==========================================

@app.get("/leads", response_model=list[LeadResponse])
def get_leads(db: Session = Depends(get_db)):

    return db.query(models.Lead).order_by(
        models.Lead.created_at.desc()
    ).all()


# ==========================================
# GET SINGLE LEAD
# ==========================================

@app.get("/leads/{lead_id}", response_model=LeadResponse)
def get_lead(
    lead_id: int,
    db: Session = Depends(get_db)
):

    lead = db.query(models.Lead).filter(
        models.Lead.id == lead_id
    ).first()

    if not lead:
        raise HTTPException(
            status_code=404,
            detail="Lead not found"
        )

    return lead


# ==========================================
# UPDATE LEAD
# ==========================================

@app.patch("/leads/{lead_id}", response_model=LeadResponse)
def update_lead(
    lead_id: int,
    lead_data: LeadUpdate,
    db: Session = Depends(get_db)
):

    lead = db.query(models.Lead).filter(
        models.Lead.id == lead_id
    ).first()

    if not lead:
        raise HTTPException(
            status_code=404,
            detail="Lead not found"
        )

    updates = lead_data.model_dump(exclude_unset=True)

    if "email" in updates and updates["email"] is not None:

        updates["email"] = str(updates["email"])

        duplicate = db.query(models.Lead).filter(
            models.Lead.email == updates["email"],
            models.Lead.id != lead_id
        ).first()

        if duplicate:
            raise HTTPException(
                status_code=409,
                detail="Another lead already uses this email"
            )

    for key, value in updates.items():
        setattr(lead, key, value)

    db.commit()
    db.refresh(lead)

    return lead


# ==========================================
# DELETE LEAD
# ==========================================

@app.delete("/leads/{lead_id}")
def delete_lead(
    lead_id: int,
    db: Session = Depends(get_db)
):

    lead = db.query(models.Lead).filter(
        models.Lead.id == lead_id
    ).first()

    if not lead:
        raise HTTPException(
            status_code=404,
            detail="Lead not found"
        )

    db.delete(lead)
    db.commit()

    return {
        "message": "Lead deleted successfully",
        "lead_id": lead_id
    }


# ==========================================
# ADD CUSTOMER INTERACTION
# ==========================================

@app.post(
    "/leads/{lead_id}/interactions",
    response_model=InteractionResponse,
    status_code=status.HTTP_201_CREATED
)
def add_interaction(
    lead_id: int,
    interaction: InteractionCreate,
    db: Session = Depends(get_db)
):

    lead = db.query(models.Lead).filter(
        models.Lead.id == lead_id
    ).first()

    if not lead:
        raise HTTPException(
            status_code=404,
            detail="Lead not found"
        )

    new_interaction = models.Interaction(
        lead_id=lead_id,
        interaction_type=interaction.interaction_type,
        content=interaction.content
    )

    db.add(new_interaction)
    db.commit()
    db.refresh(new_interaction)

    return new_interaction


# ==========================================
# GET CUSTOMER INTERACTIONS
# ==========================================

@app.get(
    "/leads/{lead_id}/interactions",
    response_model=list[InteractionResponse]
)
def get_interactions(
    lead_id: int,
    db: Session = Depends(get_db)
):

    lead = db.query(models.Lead).filter(
        models.Lead.id == lead_id
    ).first()

    if not lead:
        raise HTTPException(
            status_code=404,
            detail="Lead not found"
        )

    return db.query(models.Interaction).filter(
        models.Interaction.lead_id == lead_id
    ).order_by(
        models.Interaction.created_at.desc()
    ).all()


# ==========================================
# AI LEAD SCORING
# ==========================================

@app.post("/leads/{lead_id}/score")
def analyze_lead(
    lead_id: int,
    db: Session = Depends(get_db)
):

    lead = db.query(models.Lead).filter(
        models.Lead.id == lead_id
    ).first()

    if not lead:
        raise HTTPException(
            status_code=404,
            detail="Lead not found"
        )

    lead_data = {
        "name": lead.name,
        "company": lead.company,
        "budget": lead.budget,
        "requirement": lead.requirement,
        "source": lead.source,
        "message": ""
    }

    try:

        result = score_lead(lead_data)

        lead.lead_score = result.lead_score
        lead.temperature = result.temperature

        db.commit()
        db.refresh(lead)

        return {
            "message": "Lead scored successfully",
            "lead_id": lead.id,
            "lead_score": result.lead_score,
            "temperature": result.temperature,
            "purchase_intent": result.purchase_intent,
            "reason": result.reason,
            "recommended_action": result.recommended_action
        }

    except Exception as e:

        db.rollback()

        raise HTTPException(
            status_code=500,
            detail=str(e)
        )


# ==========================================
# AI CONVERSATION SUMMARY
# ==========================================

@app.post("/leads/{lead_id}/summary")
def get_lead_summary(
    lead_id: int,
    db: Session = Depends(get_db)
):

    lead = db.query(models.Lead).filter(
        models.Lead.id == lead_id
    ).first()

    if not lead:
        raise HTTPException(
            status_code=404,
            detail="Lead not found"
        )

    interactions = db.query(models.Interaction).filter(
        models.Interaction.lead_id == lead_id
    ).order_by(
        models.Interaction.created_at.asc()
    ).all()

    if not interactions:
        raise HTTPException(
            status_code=400,
            detail="No conversation history available"
        )

    interaction_data = [
        {
            "type": item.interaction_type,
            "content": item.content
        }
        for item in interactions
    ]

    try:

        summary = summarize_conversation(interaction_data)

        return {
            "lead_id": lead.id,
            "lead_name": lead.name,
            "summary": summary
        }

    except Exception as e:

        raise HTTPException(
            status_code=500,
            detail=str(e)
        )


# ==========================================
# AI PERSONALIZED FOLLOW-UP GENERATOR
# ==========================================

@app.post("/leads/{lead_id}/follow-up")
def create_followup(
    lead_id: int,
    db: Session = Depends(get_db)
):

    lead = db.query(models.Lead).filter(
        models.Lead.id == lead_id
    ).first()

    if not lead:
        raise HTTPException(
            status_code=404,
            detail="Lead not found"
        )

    interactions = db.query(models.Interaction).filter(
        models.Interaction.lead_id == lead_id
    ).order_by(
        models.Interaction.created_at.asc()
    ).all()

    interaction_data = [
        {
            "type": item.interaction_type,
            "content": item.content
        }
        for item in interactions
    ]

    lead_data = {
        "name": lead.name,
        "company": lead.company,
        "requirement": lead.requirement,
        "budget": lead.budget
    }

    try:

        message = generate_followup(
            lead_data,
            interaction_data
        )

        return {
            "lead_id": lead.id,
            "lead_name": lead.name,
            "followup_message": message
        }

    except Exception as e:

        raise HTTPException(
            status_code=500,
            detail=str(e)
        )
