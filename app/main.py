from fastapi import FastAPI
from app.db.session import SessionLocal, engine
from app.db.base import Base
from contextlib import asynccontextmanager
from app.api.booking import router as booking_router
from app.models.event import Event
from app.api.debug import router as debug_router
from app.models import event, booking  # noqa


# this function runs automatically when the application starts
# only once, once the application is started
# Before yield  → startup
# After yield   → shutdown
@asynccontextmanager
async def lifespan(app: FastAPI):
    Base.metadata.create_all(bind=engine)

    db = SessionLocal()
    try:
        existing_event = db.query(Event).first()
        if not existing_event:
            event_obj = Event(
                name="sample_event",
                total_seats=5,
                available_seats=5
            )
            db.add(event_obj)
            db.commit()
    finally:
        db.close()
    yield


fastapi_app = FastAPI(lifespan=lifespan)


@fastapi_app.get("/")
def health_check():
    return {"status": "perfectly fine"}


fastapi_app.include_router(booking_router)
fastapi_app.include_router(debug_router)
