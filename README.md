
# Corporate Event Management API

## Project Description
The Corporate Event Management API is a backend application built using FastAPI and PostgreSQL. It allows users to manage corporate events and attendee registrations.

## Technologies Used
- Python
- FastAPI
- PostgreSQL
- SQLAlchemy
- Pydantic
- Uvicorn

## Features
- Create, view, update, and delete events.
- Register attendees for events.
- Prevent duplicate registrations.
- Enforce event capacity limits.
- Search events by title.
- Pagination for event listings.
- Input validation and proper HTTP error responses.
- Interactive API documentation using Swagger UI.

## Project Structure
- main.py - API routes
- db.py - Database connection
- models.py - Database models
- schemas.py - Pydantic schemas
- services.py - Business logic
- requirements.txt - Project dependencies

## How to Run

1. Install dependencies:

   pip install -r requirements.txt

2. Configure your PostgreSQL database connection in db.py.

3. Start the server:

   python -m uvicorn main:app --reload

4. Open Swagger documentation:

   http://127.0.0.1:8000/docs

## Database
PostgreSQL is used to store events and attendee registrations.
