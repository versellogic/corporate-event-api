# Corporate Event Management API

Backend REST API for Acme Corp's internal event system built with FastAPI, PostgreSQL (Neon), and SQLAlchemy 2.0.

## Features
- Event CRUD (`POST`, `GET`, `PUT`, `DELETE` `/events`)
- Event registrations (`POST`, `GET` `/events/{id}/registrations`, `DELETE` `/registrations/{id}`)
- Business rules: no duplicate registration (409), capacity limit (409), 404 for non-existent event
- Pydantic validation, correct HTTP status codes, pagination (`skip`, `limit`), search/filter (`title`, `date`)
- Swagger UI at `/docs`

## Project Structure
- `app/db.py` — database connection and configuration
- `app/models.py` — SQLAlchemy database models
- `app/schemas.py` — Pydantic schemas for request validation and responses
- `app/services.py` — business logic and database operations
- `app/main.py` — API endpoints and application entry point

## Setup & Run
1. Install dependencies:
   ```bash
   pip install -r requirements.txt