from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.schemas import ClassCreate
from app.models import FitnessClass
from app.database import get_db
from app.database import SessionLocal
from app.auth import get_current_user
from app.models import User

router = APIRouter()


@router.post("/classes")
def create_class(
    cls: ClassCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    new_class = FitnessClass(**cls.dict())
    db.add(new_class)
    db.commit()
    return new_class

@router.get("/classes")
def get_classes(db: Session = Depends(get_db)):
    return db.query(FitnessClass).all()