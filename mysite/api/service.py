from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from mysite.database.models import Service
from mysite.database.schema import ServiceOutSchema, ServiceInputSchema
from mysite.database.db import SessionLocal



service_router = APIRouter(prefix="/services", tags=["Services"])


async def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@service_router.post("/", response_model=ServiceOutSchema)
async def create_service(service: ServiceInputSchema, db: Session = Depends(get_db)):
    obj = Service(**service.dict())
    db.add(obj)
    db.commit()
    db.refresh(obj)
    return obj

@service_router.get("/", response_model=List[ServiceOutSchema])
async def list_services(db: Session = Depends(get_db)):
    return db.query(Service).all()

@service_router.get("/{service_id}/", response_model=ServiceOutSchema)
async def detail_service(service_id: int, db: Session = Depends(get_db)):
    obj = db.query(Service).filter(Service.id == service_id).first()
    if not obj:
        raise HTTPException(404, "Service not found")
    return obj

@service_router.put("/{service_id}/", response_model=ServiceOutSchema)
async def update_service(service_id: int, service: ServiceInputSchema, db: Session = Depends(get_db)):
    obj = db.query(Service).filter(Service.id == service_id).first()
    if not obj:
        raise HTTPException(404, "Service not found")
    for key, value in service.dict().items():
        setattr(obj, key, value)
    db.commit()
    db.refresh(obj)
    return obj

@service_router.delete("/{service_id}/", status_code=204)
async def delete_service(service_id: int, db: Session = Depends(get_db)):
    obj = db.query(Service).filter(Service.id == service_id).first()
    if not obj:
        raise HTTPException(404, "Service not found")
    db.delete(obj)
    db.commit()
