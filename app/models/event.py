from app.db.base import Base
from sqlalchemy.sql.sqltypes import Integer, String
from sqlalchemy import Column


class Event(Base):
    __tablename__ = "events"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    total_seats = Column(Integer, nullable=False)
    available_seats = Column(Integer, nullable=False)
