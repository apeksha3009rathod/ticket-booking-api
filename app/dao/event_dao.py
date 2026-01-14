from app.models.event import Event
from sqlalchemy.orm import Session


def get_event_and_lock(db: Session, event_id: int):
    """
    fetch an event row and lock it for update
    so that no other transaction can modify it
    until the current transaction completes
    """
    event = (
        db.query(Event)
        .filter(Event.id == event_id)
        .with_for_update()  # lock the row for update, other transactions must WAIT until I finish
        .first()
    )  # return first row or None
    return event
