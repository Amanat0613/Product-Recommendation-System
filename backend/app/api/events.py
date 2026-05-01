from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from ..database import get_db
from ..models import models
from pydantic import BaseModel
from typing import Optional

router = APIRouter()

class EventCreate(BaseModel):
    user_id: int
    product_id: int
    event_type: str
    metadata: Optional[dict] = None

@router.post("/")
def log_event(event: EventCreate, db: Session = Depends(get_db)):
    new_event = models.Event(
        user_id=event.user_id,
        product_id=event.product_id,
        event_type=event.event_type,
        event_data=event.metadata
    )
    db.add(new_event)
    db.commit()
    db.refresh(new_event)
    return new_event
