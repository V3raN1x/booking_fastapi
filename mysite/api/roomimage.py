from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from mysite.database.models import RoomImage
from mysite.database.schema import RoomImageOutSchema, RoomImageInputSchema
from mysite.database.db import SessionLocal


room_image_router = APIRouter(prefix="/room-images", tags=["Room Images"])


async def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@room_image_router.post("/", response_model=RoomImageOutSchema)
async def create_room_image(room_image: RoomImageInputSchema, db: Session = Depends(get_db)):
    obj = RoomImage(**room_image.dict())
    db.add(obj)
    db.commit()
    db.refresh(obj)
    return obj


@room_image_router.get("/", response_model=List[RoomImageOutSchema])
async def list_room_images(db: Session = Depends(get_db)):
    return db.query(RoomImage).all()


@room_image_router.get("/{room_image_id}/", response_model=RoomImageOutSchema)
async def detail_room_image(room_image_id: int, db: Session = Depends(get_db)):
    obj = db.query(RoomImage).filter(RoomImage.id == room_image_id).first()
    if not obj:
        raise HTTPException(404, "RoomImage not found")
    return obj


@room_image_router.put("/{room_image_id}/", response_model=RoomImageOutSchema)
async def update_room_image(room_image_id: int, room_image: RoomImageInputSchema, db: Session = Depends(get_db)):
    obj = db.query(RoomImage).filter(RoomImage.id == room_image_id).first()
    if not obj:
        raise HTTPException(404, "RoomImage not found")
    for key, value in room_image.dict().items():
        setattr(obj, key, value)
    db.commit()
    db.refresh(obj)
    return obj


@room_image_router.delete("/{room_image_id}/", status_code=204)
async def delete_room_image(room_image_id: int, db: Session = Depends(get_db)):
    obj = db.query(RoomImage).filter(RoomImage.id == room_image_id).first()
    if not obj:
        raise HTTPException(404, "RoomImage not found")
    db.delete(obj)
    db.commit()
