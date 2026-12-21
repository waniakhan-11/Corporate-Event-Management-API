from pydantic import BaseModel, Field, ConfigDict, EmailStr
from datetime import datetime
from typing import Optional


# Schema for creating an event
class EventCreate(BaseModel):
    title: str = Field(..., min_length=1, max_length=200)
    description: Optional[str] = None
    date: datetime
    location: str = Field(..., min_length=1, max_length=200)
    max_capacity: int = Field(..., gt=0)

# Schema for updating an event
class EventUpdate(BaseModel):
    title: Optional[str] = Field(None, min_length=1, max_length=200)
    description: Optional[str] = None
    date: Optional[datetime] = None
    location: Optional[str] = Field(None, min_length=1, max_length=200)
    max_capacity: Optional[int] = Field(None, gt=0)


# Schema for displaying event details
class EventResponse(BaseModel):
    id: int
    title: str
    description: Optional[str]
    date: datetime
    location: str
    max_capacity: int

    model_config = ConfigDict(from_attributes=True)


# Schema for event registration
class RegistrationCreate(BaseModel):
    attendee_name: str = Field(..., min_length=1, max_length=150)
    attendee_email: EmailStr

# Schema for displaying registration details
class RegistrationResponse(BaseModel):
    id: int
    attendee_name: str
    attendee_email: str
    event_id: int

    model_config = ConfigDict(from_attributes=True)