"""Pydantic schemas for request validation and responses."""
from pydantic import BaseModel, Field, EmailStr
from datetime import date
from typing import Optional

class EventBase(BaseModel):
    title: str = Field(..., min_length=1)
    description: Optional[str] = None
    date: date
    location: str = Field(..., min_length=1)
    max_capacity: int = Field(..., gt=0)

class EventCreate(EventBase):
    pass

class EventUpdate(EventBase):
    pass

class EventResponse(EventBase):
    id: int
    class Config:
        from_attributes = True

class RegistrationCreate(BaseModel):
    employee_name: str = Field(..., min_length=1)
    employee_email: EmailStr

class RegistrationResponse(BaseModel):
    id: int
    event_id: int
    employee_name: str
    employee_email: str
    class Config:
        from_attributes = True