from app.dao.booking_dao import create_booking
from app.dao.event_dao import get_event_and_lock
from sqlalchemy.orm import Session


class NoSeatsAvailable(Exception):
    pass


def book_ticket(db: Session, event_id: int, user_id: int):
    try:
        event = get_event_and_lock(db=db, event_id=event_id)
        if not event:
            raise Exception("Event not found")
        if event.available_seats <= 0:
            raise NoSeatsAvailable
        event.available_seats -= 1
        create_booking(db=db, event_id=event_id, user_id=user_id)
        db.commit()
        return {"status": "booked"}
    except Exception:
        db.rollback()
        raise
