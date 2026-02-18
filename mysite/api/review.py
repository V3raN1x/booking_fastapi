from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from mysite.database.models import Review
from mysite.database.schema import ReviewOutSchema, ReviewInputSchema
from mysite.database.db import SessionLocal

review_router = APIRouter(prefix="/reviews", tags=["Reviews"])

async def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@review_router.post("/", response_model=ReviewOutSchema)
async def create_review(review: ReviewInputSchema, db: Session = Depends(get_db)):
    obj = Review(**review.dict())
    db.add(obj)
    db.commit()
    db.refresh(obj)
    return obj

@review_router.get("/", response_model=List[ReviewOutSchema])
async def list_reviews(db: Session = Depends(get_db)):
    return db.query(Review).all()

@review_router.get("/{review_id}/", response_model=ReviewOutSchema)
async def detail_review(review_id: int, db: Session = Depends(get_db)):
    obj = db.query(Review).filter(Review.id == review_id).first()
    if not obj:
        raise HTTPException(404, "Review not found")
    return obj

@review_router.put("/{review_id}/", response_model=ReviewOutSchema)
async def update_review(review_id: int, review: ReviewInputSchema, db: Session = Depends(get_db)):
    obj = db.query(Review).filter(Review.id == review_id).first()
    if not obj:
        raise HTTPException(404, "Review not found")
    for key, value in review.dict().items():
        setattr(obj, key, value)
    db.commit()
    db.refresh(obj)
    return obj

@review_router.delete("/{review_id}/", status_code=204)
async def delete_review(review_id: int, db: Session = Depends(get_db)):
    obj = db.query(Review).filter(Review.id == review_id).first()
    if not obj:
        raise HTTPException(404, "Review not found")
    db.delete(obj)
    db.commit()
