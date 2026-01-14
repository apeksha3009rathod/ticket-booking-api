Ticket Booking API

A backend API to manage event ticket bookings with correct concurrency handling, ensuring that seats are never oversold even when multiple users attempt to book simultaneously.

Features:
Create and manage events with limited seats
Book tickets concurrently without race conditions
Prevent overbooking using database-level locking
Fully dockerized setup
Automated test proving concurrency correctness

Tech Stack:
FastAPI – REST API framework
PostgreSQL – Database
SQLAlchemy – ORM
Docker & Docker Compose – Containerization
Pytest – Automated testing

High-Level Design:
Architecture Layers
app/
├── api/            # API routes
├── services/       # Business logic
├── dao/            # Database access layer
├── models/         # ORM models
├── db/             # DB session & base
└── main.py         # App entry point

Flow (Booking Request):
Client sends a /book request
Service layer starts a DB transaction
Event row is locked using SELECT ... FOR UPDATE
Seat availability is checked
Seat count is decremented atomically
Booking is saved
Transaction is committed

Concurrency Handling (Key Part):
Concurrency safety is ensured using PostgreSQL row-level locking:
The event row is locked using SELECT … FOR UPDATE
Only one transaction can modify seat count at a time
Prevents race conditions and overselling
This approach is database-driven, reliable, and production-safe.

Concurrency Test (Proof of Correctness):
A dedicated test simulates real concurrent bookings.
Test Scenario
Event has 5 seats
10 users attempt to book tickets concurrently
Expected Outcome

✅ 5 bookings succeed (HTTP 200)
❌ 5 bookings fail (HTTP 409 Conflict)
❌ No overselling occurs

Why This Test Is Valid
Uses ThreadPoolExecutor to create real parallel requests
Each thread uses its own FastAPI TestClient
Assertions validate both success and failure paths
Confirms database locking works under contention
This test proves the system handles concurrency correctly.

Running the Project (Docker):
Prerequisites
Docker
Docker Compose

Start the application
docker-compose up --build

API will be available at:
http://localhost:8800

Swagger docs:
http://localhost:8800/docs

Running Tests:
Run tests from another terminal:
pytest -v
Note: The database should be clean before running tests.
You can reset it with:
docker-compose down -v
docker-compose up --build

Design Decisions:
409 Conflict is returned when seats are unavailable (valid request, conflicting state)
Database locking is preferred over in-memory locks
Docker healthchecks ensure the API starts only after PostgreSQL is ready
Tests are isolated and deterministic

What This Project Demonstrates ?
Correct handling of race conditions
Real-world concurrency testing
Clean separation of concerns
Production-grade backend design
Dockerized, reproducible setup


👤 Author:
Apeksha Rathod
Backend Engineer (Python / FastAPI)