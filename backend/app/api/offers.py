from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from ..database import get_db
from ..services.offer_engine import offer_engine
from ..models import models

router = APIRouter()

@router.get("/{user_id}")
def get_offers(user_id: int, db: Session = Depends(get_db)):
    return offer_engine.generate_offers_for_user(user_id, db)
