from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.db.session import get_db
from app.models.event import Event

router = APIRouter()


@router.get("/debug/events")
def list_events(db: Session = Depends(get_db)):
    events = db.query(Event).all()
    return [
        {
            "id": e.id,
            "name": e.name,
            "total_seats": e.total_seats,
            "available_seats": e.available_seats,
        }
        for e in events
    ]
