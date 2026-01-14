from app.models.booking import Booking
from sqlalchemy.orm import Session


def create_booking(db: Session, event_id: int, user_id: int):
    booking = Booking(event_id=event_id, user_id=user_id)
    db.add(booking)
    # db.commit()
    return booking
