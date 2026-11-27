from typing import Literal
from datetime import datetime
from typing import Optional

from pydantic import BaseModel, EmailStr, ConfigDict, Field


class LeadCreate(BaseModel):
    name: str = Field(min_length=2, max_length=100)
    email: EmailStr
    phone: Optional[str] = None

    company: Optional[str] = None
    requirement: Optional[str] = None
    budget: Optional[float] = Field(default=None, ge=0)

    source: str = "Website"
    status: str = "New"


class LeadUpdate(BaseModel):
    name: Optional[str] = Field(default=None, min_length=2)
    email: Optional[EmailStr] = None
    phone: Optional[str] = None
    company: Optional[str] = None
    requirement: Optional[str] = None
    budget: Optional[float] = Field(default=None, ge=0)
    source: Optional[str] = None
    status: Optional[str] = None
    next_follow_up: Optional[datetime] = None


class LeadResponse(BaseModel):
    id: int
    name: str
    email: str
    phone: Optional[str] = None
    company: Optional[str] = None
    requirement: Optional[str] = None
    budget: Optional[float] = None
    source: Optional[str] = None
    status: Optional[str] = None
    lead_score: int
    temperature: str
    next_follow_up: Optional[datetime] = None
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)



class InteractionCreate(BaseModel):
    interaction_type: str = "Note"
    content: str = Field(min_length=1)


class InteractionResponse(BaseModel):
    id: int
    lead_id: int
    interaction_type: str
    content: str
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)



class LeadScoringResult(BaseModel):
    lead_score: int = Field(ge=0, le=100)

    temperature: Literal["Hot", "Warm", "Cold"]

    purchase_intent: Literal["High", "Medium", "Low", "Unknown"]

    reason: str

    recommended_action: str

