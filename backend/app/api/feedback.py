from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from ..database import get_db
from ..models import models
from pydantic import BaseModel

router = APIRouter()

class FeedbackCreate(BaseModel):
    user_id: int
    product_id: int
    action: str # 'shown', 'clicked', 'purchased', 'dismissed'

@router.post("/")
def record_feedback(feedback: FeedbackCreate, db: Session = Depends(get_db)):
    # Map feedback action to event type
    action_to_event = {
        'shown': 'view',
        'clicked': 'click',
        'purchased': 'purchase',
        'dismissed': 'dismiss'
    }
    
    event_type = action_to_event.get(feedback.action)
    if not event_type:
        raise HTTPException(status_code=400, detail="Invalid action")
        
    new_event = models.Event(
        user_id=feedback.user_id,
        product_id=feedback.product_id,
        event_type=event_type,
        event_data={"source": "feedback_loop"}
    )
    db.add(new_event)
    db.commit()
    return {"message": "Feedback recorded"}
