from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from mysite.database.models import UserProfile
from mysite.database.schema import UserProfileOutSchema, UserProfileInputSchema
from mysite.database.db import SessionLocal

user_router = APIRouter(prefix="/users", tags=["Users"])

async def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@user_router.post("/", response_model=UserProfileOutSchema)
def create_user(user: UserProfileInputSchema, db: Session = Depends(get_db)):
    obj = UserProfile(**user.dict())
    db.add(obj)
    db.commit()
    db.refresh(obj)
    return obj

@user_router.get("/", response_model=List[UserProfileOutSchema])
def list_users(db: Session = Depends(get_db)):
    return db.query(UserProfile).all()

@user_router.get("/{user_id}/", response_model=UserProfileOutSchema)
def detail_user(user_id: int, db: Session = Depends(get_db)):
    obj = db.query(UserProfile).filter(UserProfile.id == user_id).first()
    if not obj:
        raise HTTPException(404, "User not found")
    return obj

@user_router.put("/{user_id}/", response_model=UserProfileOutSchema)
def update_user(user_id: int, user: UserProfileInputSchema, db: Session = Depends(get_db)):
    obj = db.query(UserProfile).filter(UserProfile.id == user_id).first()
    if not obj:
        raise HTTPException(404, "User not found")
    for k, v in user.dict().items():
        setattr(obj, k, v)
    db.commit()
    db.refresh(obj)
    return obj

@user_router.delete("/{user_id}/", status_code=204)
def delete_user(user_id: int, db: Session = Depends(get_db)):
    obj = db.query(UserProfile).filter(UserProfile.id == user_id).first()
    if not obj:
        raise HTTPException(404, "User not found")
    db.delete(obj)
    db.commit()
