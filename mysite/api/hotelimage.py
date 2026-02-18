from fastapi import APIRouter, HTTPException, Depends, UploadFile, File
from typing import List
from sqlalchemy.orm import Session
from mysite.database.models import HotelImage
from mysite.database.schema import HotelImageOutSchema
from mysite.database.db import SessionLocal
import shutil

hotel_image_router = APIRouter(prefix="/hotel-images")

async def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@hotel_image_router.post("/", response_model=HotelImageOutSchema)
async def upload_hotel_image(hotel_id: int, file: UploadFile = File(...), db: Session = Depends(get_db)):
    file_path = f"uploads/hotels/{file.filename}"
    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    image_db = HotelImage(hotel_id=hotel_id, hotel_image=file_path)
    db.add(image_db)
    db.commit()
    db.refresh(image_db)
    return image_db


@hotel_image_router.get("/", response_model=List[HotelImageOutSchema])
async def list_hotel_images(db: Session = Depends(get_db)):
    return db.query(HotelImage).all()


@hotel_image_router.delete("/{image_id}")
async def delete_hotel_image(image_id: int, db: Session = Depends(get_db)):
    image_db = db.query(HotelImage).filter(HotelImage.id == image_id).first()
    if not image_db:
        raise HTTPException(status_code=404, detail="Hotel Image not found")

    db.delete(image_db)
    db.commit()
    return {"message": "Hotel Image deleted successfully"}