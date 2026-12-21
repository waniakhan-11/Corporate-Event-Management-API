from sqlalchemy import (
    Column, Integer, String, Text, DateTime,
    ForeignKey, UniqueConstraint
)
from sqlalchemy.orm import relationship





from db import Base


class Event(Base):
    __tablename__ = "events"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(200), nullable=False)
    description = Column(Text, nullable=True)
    date = Column(DateTime, nullable=False)
    location = Column(String(200), nullable=False)
    max_capacity = Column(Integer, nullable=False)

    # One event can have multiple registrations
    registrations = relationship(
        "Registration",
        back_populates="event",
        cascade="all, delete-orphan"
    )


class Registration(Base):
    __tablename__ = "registrations"

    __table_args__ = (
        UniqueConstraint(
            "event_id",
            "attendee_email",
            name="unique_event_attendee"
        ),
    )

    id = Column(Integer, primary_key=True, index=True)
    attendee_name = Column(String(150), nullable=False)
    attendee_email = Column(String(255), nullable=False)

    event_id = Column(
        Integer,
        ForeignKey("events.id"),
        nullable=False
    )

    event = relationship("Event", back_populates="registrations")
