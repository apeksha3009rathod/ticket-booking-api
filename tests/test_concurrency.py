from concurrent.futures import ThreadPoolExecutor

from fastapi.testclient import TestClient
from app.main import fastapi_app
from app.db.session import SessionLocal
from app.models.event import Event

import uuid


def create_test_event(seats: int = 5) -> int:
    db = SessionLocal()
    try:
        event = Event(
            name=f"concurrency_test_event_{uuid.uuid4()}",
            total_seats=seats,
            available_seats=seats,
        )
        db.add(event)
        db.commit()
        db.refresh(event)
        return event.id  # type: ignore
    finally:
        db.close()


def book_ticket_request(client, event_id: int, user_id: int):
    response = client.post(
        "/book",
        params={"event_id": event_id, "user_id": user_id},
    )
    return response.status_code


def test_concurrent_bookings():
    # five seats and ten users
    with TestClient(fastapi_app) as client:
        event_id = create_test_event(seats=5)

        users = list(range(1, 11))  # ten users
        results = []

        with ThreadPoolExecutor(max_workers=10) as executor:
            futures = [
                executor.submit(book_ticket_request, client, event_id, user_id)
                for user_id in users
            ]

            for future in futures:
                results.append(future.result())
        print(results)

        success_count = results.count(200)
        failure_count = results.count(409)

        # with 10 concurrent requests for 5 seats, exactly 5 must succeed
        # and 5 must fail;
        # otherwise, the system is either overselling or not
        # handling concurrency correctly.
        assert success_count == 5
        assert failure_count == 5
