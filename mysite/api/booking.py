from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from mysite.database.models import Booking
from mysite.database.schema import BookingInputSchema, BookingOutSchema
from mysite.database.db import SessionLocal


booking_router = APIRouter(prefix="/booking", tags=["Booking"])

async def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@booking_router.post("/", response_model=BookingOutSchema)
async def create_booking(booking: BookingInputSchema, db: Session = Depends(get_db)):
    obj = Booking(**booking.dict())
    db.add(obj)
    db.commit()
    db.refresh(obj)
    return obj

@booking_router.get("/", response_model=List[BookingOutSchema])
async def list_booking(db: Session = Depends(get_db)):
    return db.query(Booking).all()

@booking_router.get("/{booking_id}/", response_model=BookingOutSchema)
async def detail_booking(booking_id: int, db: Session = Depends(get_db)):
    obj = db.query(Booking).filter(Booking.id == booking_id).first()
    if not obj:
        raise HTTPException(404, "City not found")
    return obj

@booking_router.put("/{booking_id}/", response_model=BookingOutSchema)
async def update_booking(booking_id: int, booking: BookingOutSchema, db: Session = Depends(get_db)):
    obj = db.query(Booking).filter(Booking.id == booking_id).first()
    if not obj:
        raise HTTPException(404, "City not found")
    for key, value in booking.dict().items():
        setattr(obj, key, value)
    db.commit()
    db.refresh(obj)
    return obj

@booking_router.delete("/{booking_id}/", status_code=204)
async def delete_booking(booking_id: int, db: Session = Depends(get_db)):
    obj = db.query(Booking).filter(Booking.id == booking_id).first()
    if not obj:
        raise HTTPException(404, "City not found")
    db.delete(obj)
    db.commit()
