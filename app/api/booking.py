from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.services.booking_service import book_ticket, NoSeatsAvailable

router = APIRouter()


@router.post("/book")
def book(event_id: int, user_id: int, db: Session = Depends(get_db)):
    try:
        return book_ticket(db, event_id, user_id)
    except NoSeatsAvailable:
        raise HTTPException(status_code=409, detail="No seats available")
