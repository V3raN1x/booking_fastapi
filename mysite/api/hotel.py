from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from mysite.database.models import Hotel
from mysite.database.schema import HotelOutSchema, HotelInputSchema
from mysite.database.db import SessionLocal


hotel_router = APIRouter(prefix="/hotels", tags=["Hotels"])


country_router = APIRouter(prefix="/countries", tags=["Countries"])

async def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@hotel_router.post("/", response_model=HotelOutSchema)
async def create_hotel(hotel: HotelInputSchema, db: Session = Depends(get_db)):
    obj = Hotel(**hotel.dict())
    db.add(obj)
    db.commit()
    db.refresh(obj)
    return obj

@hotel_router.get("/", response_model=List[HotelOutSchema])
async def list_hotels(db: Session = Depends(get_db)):
    return db.query(Hotel).all()

@hotel_router.get("/{hotel_id}/", response_model=HotelOutSchema)
async def detail_hotel(hotel_id: int, db: Session = Depends(get_db)):
    obj = db.query(Hotel).filter(Hotel.id == hotel_id).first()
    if not obj:
        raise HTTPException(404, "Hotel not found")
    return obj

@hotel_router.put("/{hotel_id}/", response_model=HotelOutSchema)
async def update_hotel(hotel_id: int, hotel: HotelInputSchema, db: Session = Depends(get_db)):
    obj = db.query(Hotel).filter(Hotel.id == hotel_id).first()
    if not obj:
        raise HTTPException(404, "Hotel not found")
    for key, value in hotel.dict().items():
        setattr(obj, key, value)
    db.commit()
    db.refresh(obj)
    return obj

@hotel_router.delete("/{hotel_id}/", status_code=204)
async def delete_hotel(hotel_id: int, db: Session = Depends(get_db)):
    obj = db.query(Hotel).filter(Hotel.id == hotel_id).first()
    if not obj:
        raise HTTPException(404, "Hotel not found")
    db.delete(obj)
    db.commit()
