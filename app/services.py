"""Business logic and database operations."""
from sqlalchemy.orm import Session
from fastapi import HTTPException
from models import Event, Registration
from schemas import EventCreate, EventUpdate, RegistrationCreate

def create_event(db: Session, data: EventCreate):
    """Create and persist a new event."""
    event = Event(**data.model_dump())
    db.add(event); db.commit(); db.refresh(event)
    return event

def get_events(db: Session, skip: int = 0, limit: int = 10, title: str = None, date_filter=None):
    """List events with pagination and optional filters."""
    q = db.query(Event)
    if title: q = q.filter(Event.title.ilike(f"%{title}%"))
    if date_filter: q = q.filter(Event.date == date_filter)
    return q.offset(skip).limit(limit).all()

def get_event(db: Session, event_id: int):
    """Return one event or 404."""
    event = db.query(Event).filter(Event.id == event_id).first()
    if not event:
        raise HTTPException(status_code=404, detail="Event not found")
    return event

def update_event(db: Session, event_id: int, data: EventUpdate):
    """Update an existing event."""
    event = get_event(db, event_id)
    for k, v in data.model_dump().items():
        setattr(event, k, v)
    db.commit(); db.refresh(event)
    return event

def delete_event(db: Session, event_id: int):
    """Delete an event."""
    event = get_event(db, event_id)
    db.delete(event); db.commit()

def register_attendee(db: Session, event_id: int, data: RegistrationCreate):
    """Register an attendee with duplicate + capacity rules."""
    event = get_event(db, event_id)

    existing = db.query(Registration).filter(
        Registration.event_id == event_id,
        Registration.employee_email == data.employee_email
    ).first()
    if existing:
        raise HTTPException(status_code=409, detail="Already registered for this event")

    count = db.query(Registration).filter(Registration.event_id == event_id).count()
    if count >= event.max_capacity:
        raise HTTPException(status_code=409, detail="Event capacity reached")

    reg = Registration(event_id=event_id, **data.model_dump())
    db.add(reg); db.commit(); db.refresh(reg)
    return reg

def get_registrations(db: Session, event_id: int):
    """List all registrations for an event."""
    get_event(db, event_id)
    return db.query(Registration).filter(Registration.event_id == event_id).all()

def cancel_registration(db: Session, reg_id: int):
    """Delete a registration by id."""
    reg = db.query(Registration).filter(Registration.id == reg_id).first()
    if not reg:
        raise HTTPException(status_code=404, detail="Registration not found")
    db.delete(reg); db.commit()