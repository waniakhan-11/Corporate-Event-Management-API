from fastapi import FastAPI, Depends, HTTPException, status, Query
from sqlalchemy.orm import Session

import models
import services
from db import engine, SessionLocal
from schemas import (
    EventCreate,
    EventUpdate,
    EventResponse,
    RegistrationCreate,
    RegistrationResponse
)

# Create database tables
models.Base.metadata.create_all(bind=engine)

# Create FastAPI application
app = FastAPI(
    title="Corporate Event Management API",
    description="API for managing corporate events and registrations",
    version="1.0.0"
)


# Database connection dependency
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# ---------------- EVENTS ----------------

@app.post(
    "/events",
    response_model=EventResponse,
    status_code=201,
    tags=["Events"],
    summary="Create a new event",
    description="Create a corporate event with title, date, location, and maximum capacity."
)
def create_event(event: EventCreate, db: Session = Depends(get_db)):
    return services.create_event(db, event)


@app.get(
    "/events",
    response_model=list[EventResponse],
    tags=["Events"],
    summary="Get all events",
    description="Retrieve all events with pagination and optional title search."
)
def get_events(
    skip: int = Query(0, ge=0),
    limit: int = Query(10, ge=1, le=100),
    search: str = Query(None, min_length=1),
    db: Session = Depends(get_db)
):
    return services.get_events(
        db,
        skip=skip,
        limit=limit,
        search=search
    )

@app.get(
    "/events/{event_id}",
    response_model=EventResponse,
    tags=["Events"],
    summary="Get event by ID",
    description="Retrieve details of a specific event using its ID."
)
def get_event(event_id: int, db: Session = Depends(get_db)):
    event = services.get_event(db, event_id)

    if not event:
        raise HTTPException(status_code=404, detail="Event not found")

    return event


@app.put(
    "/events/{event_id}",
    response_model=EventResponse,
    tags=["Events"],
    summary="Update an event",
    description="Update the details of an existing event using its ID."
)
def update_event(event_id: int, event_data: EventUpdate, db: Session = Depends(get_db)):
    event = services.update_event(db, event_id, event_data)

    if not event:
        raise HTTPException(status_code=404, detail="Event not found")

    return event


@app.delete(
    "/events/{event_id}",
    status_code=204,
    tags=["Events"],
    summary="Delete an event",
    description="Delete an existing event using its ID."
)
def delete_event(event_id: int, db: Session = Depends(get_db)):
    deleted = services.delete_event(db, event_id)

    if not deleted:
        raise HTTPException(status_code=404, detail="Event not found")


# ---------------- REGISTRATIONS ----------------

@app.post(
    "/events/{event_id}/registrations",
    response_model=RegistrationResponse,
    status_code=201,
    tags=["Registrations"],
    summary="Register an attendee",
    description="Register an attendee for an event. Duplicate registrations and full events are not allowed."
)
def create_registration(
    event_id: int,
    registration_data: RegistrationCreate,
    db: Session = Depends(get_db)
):
    result = services.create_registration(db, event_id, registration_data)

    if result == "event_not_found":
        raise HTTPException(status_code=404, detail="Event not found")

    if result == "duplicate":
        raise HTTPException(status_code=409, detail="Attendee is already registered")

    if result == "capacity_full":
        raise HTTPException(status_code=409, detail="Event capacity is full")

    return result


@app.get(
    "/events/{event_id}/registrations",
    response_model=list[RegistrationResponse],
    tags=["Registrations"],
    summary="Get event registrations",
    description="Retrieve all attendees registered for a specific event."
)
def get_registrations(event_id: int, db: Session = Depends(get_db)):
    if not services.get_event(db, event_id):
        raise HTTPException(status_code=404, detail="Event not found")

    return services.get_registrations(db, event_id)


@app.delete(
    "/registrations/{registration_id}",
    status_code=204,
    tags=["Registrations"],
    summary="Delete a registration",
    description="Remove an attendee's registration using its registration ID."
)
def delete_registration(registration_id: int, db: Session = Depends(get_db)):
    deleted = services.delete_registration(db, registration_id)

    if not deleted:
        raise HTTPException(status_code=404, detail="Registration not found")