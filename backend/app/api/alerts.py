from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from ..database import get_db
from ..models import models
from pydantic import BaseModel

router = APIRouter()

class PreferenceUpdate(BaseModel):
    back_in_stock: bool = None
    price_drop: bool = None
    new_arrivals: bool = None
    abandoned_cart: bool = None
    flash_sale: bool = None

@router.get("/preferences/{user_id}")
def get_preferences(user_id: int, db: Session = Depends(get_db)):
    prefs = db.query(models.AlertPreference).filter(models.AlertPreference.user_id == user_id).first()
    if not prefs:
        raise HTTPException(status_code=404, detail="Preferences not found")
    return prefs

@router.put("/preferences/{user_id}")
def update_preferences(user_id: int, update: PreferenceUpdate, db: Session = Depends(get_db)):
    prefs = db.query(models.AlertPreference).filter(models.AlertPreference.user_id == user_id).first()
    if not prefs:
        raise HTTPException(status_code=404, detail="Preferences not found")
        
    if update.back_in_stock is not None: prefs.back_in_stock = update.back_in_stock
    if update.price_drop is not None: prefs.price_drop = update.price_drop
    if update.new_arrivals is not None: prefs.new_arrivals = update.new_arrivals
    if update.abandoned_cart is not None: prefs.abandoned_cart = update.abandoned_cart
    if update.flash_sale is not None: prefs.flash_sale = update.flash_sale
    
    db.commit()
    db.refresh(prefs)
    return prefs
