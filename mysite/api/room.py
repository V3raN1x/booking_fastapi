from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from mysite.database.models import Room
from mysite.database.schema import RoomOutSchema, RoomInputSchema
from mysite.database.db import SessionLocal

room_router = APIRouter(prefix="/rooms", tags=["Rooms"])

async def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@room_router.post("/", response_model=RoomOutSchema)
async def create_room(room: RoomInputSchema, db: Session = Depends(get_db)):
    obj = Room(**room.dict())
    db.add(obj)
    db.commit()
    db.refresh(obj)
    return obj

@room_router.get("/", response_model=List[RoomOutSchema])
async def list_rooms(db: Session = Depends(get_db)):
    return db.query(Room).all()

@room_router.get("/{room_id}/", response_model=RoomOutSchema)
async def detail_room(room_id: int, db: Session = Depends(get_db)):
    obj = db.query(Room).filter(Room.id == room_id).first()
    if not obj:
        raise HTTPException(404, "Room not found")
    return obj

@room_router.put("/{room_id}/", response_model=RoomOutSchema)
async def update_room(room_id: int, room: RoomInputSchema, db: Session = Depends(get_db)):
    obj = db.query(Room).filter(Room.id == room_id).first()
    if not obj:
        raise HTTPException(404, "Room not found")
    for key, value in room.dict().items():
        setattr(obj, key, value)
    db.commit()
    db.refresh(obj)
    return obj

@room_router.delete("/{room_id}/", status_code=204)
async def delete_room(room_id: int, db: Session = Depends(get_db)):
    obj = db.query(Room).filter(Room.id == room_id).first()
    if not obj:
        raise HTTPException(404, "Room not found")
    db.delete(obj)
    db.commit()
