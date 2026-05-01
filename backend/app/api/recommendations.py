from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from ..database import get_db
from ..services.recommender import recommender_service
from ..services.content_based import content_service
from ..models import models

router = APIRouter()

@router.get("/{user_id}")
def get_recommendations(user_id: int, limit: int = 10, db: Session = Depends(get_db)):
    return recommender_service.get_personalized_recommendations(user_id, db, limit=limit)

@router.get("/{user_id}/similar/{product_id}")
def get_similar_products(user_id: int, product_id: int, limit: int = 5, db: Session = Depends(get_db)):
    return content_service.get_similar_products(product_id, db, limit=limit)
