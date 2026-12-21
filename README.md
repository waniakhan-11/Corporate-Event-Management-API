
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

   ```bash
   pip install -r requirements.txt
   ```

2. Configure your database connection:

   Create a `.env` file in the project root folder and add:

   ```env
   DATABASE_URL=postgresql+psycopg2://postgres:YOUR_PASSWORD@localhost:5432/event_management
   ```

   Replace `YOUR_PASSWORD` with your PostgreSQL password. If your password contains `@`, encode it as `%40`.

3. Start the server:

   ```bash
   python -m uvicorn main:app --reload
   ```

4. Open Swagger documentation:

   `http://127.0.0.1:8000/docs`

## Database
PostgreSQL is used to store events and attendee registrations.
