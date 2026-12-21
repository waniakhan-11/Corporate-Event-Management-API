from sqlalchemy.orm import Session
from models import Event, Registration
from schemas import EventCreate, EventUpdate, RegistrationCreate


# Create a new event
def create_event(db: Session, event: EventCreate):
    new_event = Event(**event.model_dump())
    db.add(new_event)
    db.commit()
    db.refresh(new_event)
    return new_event




# Get all events
def get_events(db: Session, skip: int = 0, limit: int = 10, search: str = None):
    query = db.query(Event)

    # Search events by title
    if search:
        query = query.filter(Event.title.ilike(f"%{search}%"))

    # Pagination
    return query.offset(skip).limit(limit).all()

# Get one event by ID
def get_event(db: Session, event_id: int):
    return db.query(Event).filter(Event.id == event_id).first()


# Update an event
def update_event(db: Session, event_id: int, event_data: EventUpdate):
    event = get_event(db, event_id)

    if not event:
        return None

    update_data = event_data.model_dump(exclude_unset=True)

    for key, value in update_data.items():
        setattr(event, key, value)

    db.commit()
    db.refresh(event)
    return event


# Delete an event
def delete_event(db: Session, event_id: int):
    event = get_event(db, event_id)

    if not event:
        return False

    db.delete(event)
    db.commit()
    return True


# Register an attendee for an event
def create_registration(db: Session, event_id: int, registration_data: RegistrationCreate):
    event = get_event(db, event_id)

    if not event:
        return "event_not_found"

    # Check whether the attendee is already registered
    existing_registration = db.query(Registration).filter(
        Registration.event_id == event_id,
        Registration.attendee_email == registration_data.attendee_email
    ).first()

    if existing_registration:
        return "duplicate"

    # Check event capacity
    total_registrations = db.query(Registration).filter(
        Registration.event_id == event_id
    ).count()

    if total_registrations >= event.max_capacity:
        return "capacity_full"

    new_registration = Registration(
        attendee_name=registration_data.attendee_name,
        attendee_email=registration_data.attendee_email,
        event_id=event_id
    )

    db.add(new_registration)
    db.commit()
    db.refresh(new_registration)

    return new_registration


# Get registrations for an event
def get_registrations(db: Session, event_id: int):
    return db.query(Registration).filter(
        Registration.event_id == event_id
    ).all()


# Delete a registration
def delete_registration(db: Session, registration_id: int):
    registration = db.query(Registration).filter(
        Registration.id == registration_id
    ).first()

    if not registration:
        return False

    db.delete(registration)
    db.commit()
    return True