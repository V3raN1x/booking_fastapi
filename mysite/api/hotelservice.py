from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from mysite.database.models import HotelService
from mysite.database.schema import HotelImageInputSchema, HotelImageOutSchema
from mysite.database.db import SessionLocal


HotelService_router = APIRouter(prefix="/hotel_service", tags=["HotelService"])

async def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@HotelService_router.post("/", response_model=HotelImageOutSchema)
async def create_hotel_service(hotel_service: HotelImageInputSchema, db: Session = Depends(get_db)):
    obj = HotelService(**hotel_service.dict())
    db.add(obj)
    db.commit()
    db.refresh(obj)
    return obj

@HotelService_router.get("/", response_model=List[HotelImageOutSchema])
async def list_hotel_service(db: Session = Depends(get_db)):
    return db.query(HotelService).all()

@HotelService_router.get("/{hotel_id}/", response_model=HotelImageOutSchema)
async def detail_hotel_service(hotel_id: int, db: Session = Depends(get_db)):
    obj = db.query(HotelService).filter(hotel_id == HotelService.id).first()
    if not obj:
        raise HTTPException(404, "City not found")
    return obj

@HotelService_router.put("/{hotel_id}/", response_model=HotelImageOutSchema)
async def update_hotel_service(hotel_id: int, hotel_service: HotelImageOutSchema, db: Session = Depends(get_db)):
    obj = db.query(HotelService).filter(hotel_id == HotelService.id).first()
    if not obj:
        raise HTTPException(404, "City not found")
    for key, value in hotel_service.dict().items():
        setattr(obj, key, value)
    db.commit()
    db.refresh(obj)
    return obj

@HotelService_router.delete("/{hotel_id}/", status_code=204)
async def delete_hotel_service(hotel_id: int, db: Session = Depends(get_db)):
    obj = db.query(HotelService).filter(hotel_id == HotelService.id).first()
    if not obj:
        raise HTTPException(404, "City not found")
    db.delete(obj)
    db.commit()
