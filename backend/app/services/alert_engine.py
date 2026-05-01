import smtplib
from email.mime.text import MIMEText
from sqlalchemy.orm import Session
from ..models import models
from ..config import settings
from datetime import datetime, timedelta
from sqlalchemy import func

class AlertEngine:
    def send_email(self, to, subject, body):
        if not settings.GMAIL_USER or not settings.GMAIL_APP_PASSWORD:
            print(f"Skipping email to {to}: SMTP credentials not set")
            return False
            
        msg = MIMEText(body)
        msg["Subject"] = subject
        msg["From"] = settings.GMAIL_USER
        msg["To"] = to
        
        try:
            with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
                server.login(settings.GMAIL_USER, settings.GMAIL_APP_PASSWORD)
                server.send_message(msg)
            return True
        except Exception as e:
            print(f"Error sending email: {e}")
            return False

    def run_alert_checks(self, db: Session):
        users = db.query(models.User).all()
        for user in users:
            # Check rate limit (max 3 per day)
            today_alerts = db.query(models.AlertLog).filter(
                models.AlertLog.user_id == user.id,
                models.AlertLog.sent_at >= datetime.now().replace(hour=0, minute=0, second=0)
            ).count()
            
            if today_alerts >= settings.ALERT_DAILY_LIMIT:
                continue
                
            prefs = db.query(models.AlertPreference).filter(models.AlertPreference.user_id == user.id).first()
            if not prefs: continue
            
            # 1. Back in stock
            if prefs.back_in_stock:
                self._check_back_in_stock(user, db)
                
            # 2. Price drop
            if prefs.price_drop:
                self._check_price_drop(user, db)
                
            # 3. Abandoned cart
            if prefs.abandoned_cart:
                self._check_abandoned_cart(user, db)

    def _check_back_in_stock(self, user, db: Session):
        wishlist_items = db.query(models.Wishlist).filter(models.Wishlist.user_id == user.id).all()
        for item in wishlist_items:
            product = db.query(models.Product).filter(models.Product.id == item.product_id).first()
            if product and product.inventory > 0:
                # Check if we already sent this alert recently
                already_sent = db.query(models.AlertLog).filter(
                    models.AlertLog.user_id == user.id,
                    models.AlertLog.alert_type == f"back_in_stock_{product.id}",
                    models.AlertLog.sent_at >= datetime.now() - timedelta(days=7)
                ).first()
                
                if not already_sent:
                    success = self.send_email(
                        user.email, 
                        "Back in Stock!", 
                        f"Good news! {product.name} is back in stock."
                    )
                    if success:
                        self._log_alert(user.id, f"back_in_stock_{product.id}", db)

    def _check_price_drop(self, user, db: Session):
        # Items viewed 2+ times
        viewed_items = db.query(
            models.Event.product_id, 
            func.count(models.Event.id)
        ).filter(
            models.Event.user_id == user.id,
            models.Event.event_type == 'view'
        ).group_by(models.Event.product_id).having(func.count(models.Event.id) >= 2).all()
        
        for p_id, count in viewed_items:
            product = db.query(models.Product).filter(models.Product.id == p_id).first()
            # Logic for price drop would need history, for now simulate
            # Or just check if there's an active offer
            pass

    def _check_abandoned_cart(self, user, db: Session):
        # Last add_to_cart > 2 hours ago and no purchase since
        last_cart_event = db.query(models.Event).filter(
            models.Event.user_id == user.id,
            models.Event.event_type == 'add_to_cart'
        ).order_by(models.Event.created_at.desc()).first()
        
        if last_cart_event and last_cart_event.created_at < datetime.now() - timedelta(hours=2):
            last_purchase = db.query(models.Order).filter(
                models.Order.user_id == user.id,
                models.Order.created_at > last_cart_event.created_at
            ).first()
            
            if not last_purchase:
                already_sent = db.query(models.AlertLog).filter(
                    models.AlertLog.user_id == user.id,
                    models.AlertLog.alert_type == "abandoned_cart",
                    models.AlertLog.sent_at >= datetime.now() - timedelta(days=1)
                ).first()
                
                if not already_sent:
                    self.send_email(user.email, "Forgot something?", "You have items left in your cart!")
                    self._log_alert(user.id, "abandoned_cart", db)

    def _log_alert(self, user_id, alert_type, db: Session):
        log = models.AlertLog(user_id=user_id, alert_type=alert_type)
        db.add(log)
        db.commit()

alert_engine = AlertEngine()
