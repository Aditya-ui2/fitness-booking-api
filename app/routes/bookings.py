from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.schemas import BookClass
from app.database import get_db
from app.models import FitnessClass, Booking
from app.database import SessionLocal

router = APIRouter()

@router.post("/book")
def book_class(data: BookClass, db: Session = Depends(get_db)):
    cls = db.query(FitnessClass).filter(FitnessClass.id == data.class_id).first()
    if not cls or cls.availableSlots <= 0:
        raise HTTPException(400, "No slots available")

    cls.availableSlots -= 1
    booking = Booking(class_id=data.class_id, user_id=1)
    db.add(booking)
    db.commit()
    return {"message": "Booking successful"}