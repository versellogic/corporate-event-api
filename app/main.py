"""API endpoints and application entry point."""
from fastapi import FastAPI, Depends, Query
from sqlalchemy.orm import Session
from typing import Optional
from datetime import date
from db import engine, Base, get_db
import models, schemas, services

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Corporate Event Management API", version="1.0.0")

@app.post("/events", response_model=schemas.EventResponse, status_code=201, tags=["Events"])
def create_event(event: schemas.EventCreate, db: Session = Depends(get_db)):
    return services.create_event(db, event)

@app.get("/events", response_model=list[schemas.EventResponse], tags=["Events"])
def list_events(
    skip: int = Query(0, ge=0),
    limit: int = Query(10, ge=1, le=100),
    title: Optional[str] = None,
    date_filter: Optional[date] = Query(None, alias="date"),
    db: Session = Depends(get_db),
):
    return services.get_events(db, skip, limit, title, date_filter)

@app.get("/events/{event_id}", response_model=schemas.EventResponse, tags=["Events"])
def get_event(event_id: int, db: Session = Depends(get_db)):
    return services.get_event(db, event_id)

@app.put("/events/{event_id}", response_model=schemas.EventResponse, tags=["Events"])
def update_event(event_id: int, data: schemas.EventUpdate, db: Session = Depends(get_db)):
    return services.update_event(db, event_id, data)

@app.delete("/events/{event_id}", status_code=204, tags=["Events"])
def delete_event(event_id: int, db: Session = Depends(get_db)):
    services.delete_event(db, event_id)

@app.post("/events/{event_id}/registrations", response_model=schemas.RegistrationResponse, status_code=201, tags=["Registrations"])
def register(event_id: int, data: schemas.RegistrationCreate, db: Session = Depends(get_db)):
    return services.register_attendee(db, event_id, data)

@app.get("/events/{event_id}/registrations", response_model=list[schemas.RegistrationResponse], tags=["Registrations"])
def list_registrations(event_id: int, db: Session = Depends(get_db)):
    return services.get_registrations(db, event_id)

@app.delete("/registrations/{reg_id}", status_code=204, tags=["Registrations"])
def cancel(reg_id: int, db: Session = Depends(get_db)):
    services.cancel_registration(db, reg_id)