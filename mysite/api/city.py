from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from mysite.database.models import City
from mysite.database.schema import CityOutSchema, CityInputSchema
from mysite.database.db import SessionLocal


city_router = APIRouter(prefix="/cities", tags=["Cities"])

async def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@city_router.post("/", response_model=CityOutSchema)
async def create_city(city: CityInputSchema, db: Session = Depends(get_db)):
    obj = City(**city.dict())
    db.add(obj)
    db.commit()
    db.refresh(obj)
    return obj

@city_router.get("/", response_model=List[CityOutSchema])
async def list_cities(db: Session = Depends(get_db)):
    return db.query(City).all()

@city_router.get("/{city_id}/", response_model=CityOutSchema)
async def detail_city(city_id: int, db: Session = Depends(get_db)):
    obj = db.query(City).filter(City.id == city_id).first()
    if not obj:
        raise HTTPException(404, "City not found")
    return obj

@city_router.put("/{city_id}/", response_model=CityOutSchema)
async def update_city(city_id: int, city: CityInputSchema, db: Session = Depends(get_db)):
    obj = db.query(City).filter(City.id == city_id).first()
    if not obj:
        raise HTTPException(404, "City not found")
    for key, value in city.dict().items():
        setattr(obj, key, value)
    db.commit()
    db.refresh(obj)
    return obj

@city_router.delete("/{city_id}/", status_code=204)
async def delete_city(city_id: int, db: Session = Depends(get_db)):
    obj = db.query(City).filter(City.id == city_id).first()
    if not obj:
        raise HTTPException(404, "City not found")
    db.delete(obj)
    db.commit()
