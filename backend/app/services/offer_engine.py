from sqlalchemy.orm import Session
from ..models import models
from datetime import datetime, timedelta
from sqlalchemy import func

class OfferEngine:
    def generate_offers_for_user(self, user_id: int, db: Session):
        user = db.query(models.User).filter(models.User.id == user_id).first()
        if not user:
            return []
            
        segment = self._determine_segment(user, db)
        user.segment = segment
        db.commit()
        
        # Check existing active offers
        active_offers = db.query(models.Offer).filter(
            models.Offer.user_id == user_id,
            models.Offer.expires_at > datetime.now(),
            models.Offer.claimed == False
        ).all()
        
        if active_offers:
            return active_offers
            
        # Generate new offers based on segment
        new_offers = []
        if segment == models.UserSegment.PRICE_SENSITIVE:
            new_offers.append(self._create_discount_offer(user_id, "Percentage Discount", 15, db))
        elif segment == models.UserSegment.BRAND_LOYAL:
            new_offers.append(self._create_discount_offer(user_id, "Loyalty Reward", 10, db))
        elif segment == models.UserSegment.TREND_FOLLOWER:
            new_offers.append(self._create_discount_offer(user_id, "New Arrival Special", 5, db))
        elif segment == models.UserSegment.BULK_BUYER:
            new_offers.append(self._create_discount_offer(user_id, "Bundle Deal", 20, db))
            
        return new_offers

    def _determine_segment(self, user, db: Session):
        # Simple segmentation logic based on purchase history
        orders = db.query(models.Order).filter(models.Order.user_id == user.id).all()
        if not orders:
            return models.UserSegment.TREND_FOLLOWER
            
        total_spent = sum([o.total_value for o in orders])
        avg_order_value = total_spent / len(orders)
        
        # If they buy many items in one go
        total_items = db.query(func.sum(models.OrderItem.quantity)).join(models.Order).filter(models.Order.user_id == user.id).scalar() or 0
        avg_items_per_order = total_items / len(orders)
        
        if avg_items_per_order > 5:
            return models.UserSegment.BULK_BUYER
        if avg_order_value > 500: # Assuming currency units
            return models.UserSegment.BRAND_LOYAL
        
        # Check if they click on many discounted items (simulated)
        # For simplicity, default to price-sensitive if they have many views but few purchases
        views = db.query(models.Event).filter(models.Event.user_id == user.id, models.Event.event_type == 'view').count()
        if views > 20 and len(orders) < 2:
            return models.UserSegment.PRICE_SENSITIVE
            
        return models.UserSegment.TREND_FOLLOWER

    def _create_discount_offer(self, user_id: int, offer_type: str, discount: int, db: Session):
        # Pick a random product for the offer
        product = db.query(models.Product).order_by(func.rand()).first()
        if not product:
            return None
            
        offer = models.Offer(
            user_id=user_id,
            type=offer_type,
            discount_pct=discount,
            product_id=product.id,
            expires_at=datetime.now() + timedelta(days=3)
        )
        db.add(offer)
        db.commit()
        db.refresh(offer)
        return offer

offer_engine = OfferEngine()
