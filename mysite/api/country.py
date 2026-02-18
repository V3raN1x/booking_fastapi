from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from mysite.database.models import Country
from mysite.database.schema import CountryOutSchema, CountryInputSchema
from mysite.database.db import SessionLocal

country_router = APIRouter(prefix="/countries", tags=["Countries"])

async def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@country_router.post("/", response_model=CountryOutSchema)
async def create_country(country: CountryInputSchema, db: Session = Depends(get_db)):
    obj = Country(**country.dict())
    db.add(obj)
    db.commit()
    db.refresh(obj)
    return obj

@country_router.get("/", response_model=List[CountryOutSchema])
async def list_countries(db: Session = Depends(get_db)):
    return db.query(Country).all()

@country_router.get("/{country_id}/", response_model=CountryOutSchema)
async def detail_country(country_id: int, db: Session = Depends(get_db)):
    obj = db.query(Country).filter(Country.id == country_id).first()
    if not obj:
        raise HTTPException(404, "Country not found")
    return obj

@country_router.put("/{country_id}/", response_model=CountryOutSchema)
async def update_country(country_id: int, country: CountryInputSchema, db: Session = Depends(get_db)):
    obj = db.query(Country).filter(Country.id == country_id).first()
    if not obj:
        raise HTTPException(404, "Country not found")
    for key, value in country.dict().items():
        setattr(obj, key, value)
    db.commit()
    db.refresh(obj)
    return obj

@country_router.delete("/{country_id}/", status_code=204)
async def delete_country(country_id: int, db: Session = Depends(get_db)):
    obj = db.query(Country).filter(Country.id == country_id).first()
    if not obj:
        raise HTTPException(404, "Country not found")
    db.delete(obj)
    db.commit()

