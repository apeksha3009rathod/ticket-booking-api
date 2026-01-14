from app.db.base import Base
from sqlalchemy.sql.sqltypes import Integer, DateTime
from sqlalchemy import Column
from sqlalchemy.sql import func


class Booking(Base):
    __tablename__ = "bookings"

    id = Column(Integer, nullable=False, primary_key=True, index=True)
    event_id = Column(Integer, nullable=False)
    user_id = Column(Integer, nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
